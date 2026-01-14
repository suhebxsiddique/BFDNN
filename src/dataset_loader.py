"""
Real Dataset Loader for MIT-BIH Arrhythmia Database
Downloads and preprocesses ECG data for federated learning
"""

import numpy as np
import os
from pathlib import Path
from typing import Tuple, Optional
import urllib.request
import zipfile
import shutil

# Optional import for wfdb (only needed for MIT-BIH)
try:
    import wfdb
    WFDB_AVAILABLE = True
except ImportError:
    WFDB_AVAILABLE = False
    wfdb = None


def download_mitbih_dataset(data_dir: str = "data/mitbih") -> str:
    """
    Download MIT-BIH Arrhythmia Database from PhysioNet.
    
    Note: This requires PhysioNet credentials. For automatic download,
    you need to sign up at https://physionet.org/ and use wfdb package.
    
    Args:
        data_dir: Directory to save the dataset.
        
    Returns:
        Path to the dataset directory.
    """
    if not WFDB_AVAILABLE:
        raise ImportError(
            "wfdb package is required for MIT-BIH dataset. "
            "Install it with: pip install wfdb>=4.1.0"
        )
    
    data_path = Path(data_dir)
    data_path.mkdir(parents=True, exist_ok=True)
    
    print(f"Downloading MIT-BIH Arrhythmia Database to {data_path}...")
    print("Note: This requires PhysioNet account. If download fails,")
    print("please download manually from: https://physionet.org/content/mitdb/1.0.0/")
    
    try:
        # Download using wfdb (requires PhysioNet credentials)
        # For public access, you may need to set credentials
        wfdb.dl_database('mitdb', data_path)
        print(f"[OK] Dataset downloaded successfully to {data_path}")
        return str(data_path)
    except Exception as e:
        print(f"[WARNING] Automatic download failed: {e}")
        print("\nManual download instructions:")
        print("1. Visit: https://physionet.org/content/mitdb/1.0.0/")
        print("2. Sign up for a free account")
        print("3. Download the dataset")
        print(f"4. Extract to: {data_path}")
        return str(data_path)


def load_mitbih_record(record_path: str, record_name: str) -> Tuple[np.ndarray, np.ndarray]:
    """
    Load a single MIT-BIH record and extract beats with annotations.
    
    Args:
        record_path: Path to the directory containing the record.
        record_name: Name of the record (e.g., '100').
        
    Returns:
        Tuple of (signals, annotations) where:
        - signals: ECG signal data
        - annotations: Beat annotations (normal vs abnormal)
    """
    if not WFDB_AVAILABLE:
        raise ImportError(
            "wfdb package is required for MIT-BIH dataset. "
            "Install it with: pip install wfdb>=4.1.0"
        )
    
    try:
        # Read the record
        record = wfdb.rdrecord(os.path.join(record_path, record_name))
        annotation = wfdb.rdann(os.path.join(record_path, record_name), 'atr')
        
        # Get signal (usually MLII lead)
        signal = record.p_signal[:, 0]  # Use first channel
        
        # Extract beats around R-peaks
        # Normal beats: annotation symbol 'N'
        # Abnormal beats: other symbols (V, L, R, A, etc.)
        normal_symbols = ['N']
        abnormal_symbols = ['V', 'L', 'R', 'A', 'a', 'J', 'S', 'E', 'j', 'e', 'F', 'Q', '/', 'f']
        
        beats = []
        labels = []
        
        # Extract 187 samples around each R-peak (similar to our synthetic data)
        window_size = 187
        half_window = window_size // 2
        
        for i, sample in enumerate(annotation.sample):
            # Skip if too close to boundaries
            if sample < half_window or sample + half_window >= len(signal):
                continue
            
            # Extract beat
            beat = signal[sample - half_window:sample + half_window + 1]
            
            # Normalize
            beat = (beat - np.mean(beat)) / (np.std(beat) + 1e-8)
            
            # Determine label
            symbol = annotation.symbol[i]
            if symbol in normal_symbols:
                label = 0  # Normal
            elif symbol in abnormal_symbols:
                label = 1  # Anomaly
            else:
                continue  # Skip unknown symbols
            
            beats.append(beat)
            labels.append(label)
        
        return np.array(beats), np.array(labels)
    
    except Exception as e:
        print(f"Error loading record {record_name}: {e}")
        return np.array([]), np.array([])


def load_mitbih_dataset(
    data_dir: str = "data/mitbih",
    records: Optional[list] = None,
    download: bool = False
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Load MIT-BIH Arrhythmia Database for anomaly detection.
    
    Args:
        data_dir: Directory containing MIT-BIH dataset.
        records: List of record numbers to load (e.g., [100, 101, 102]).
                 If None, loads all available records.
        download: Whether to attempt automatic download.
        
    Returns:
        Tuple of (X, y) where:
        - X: Array of shape (n_samples, 187, 1) - ECG beats
        - y: Array of shape (n_samples,) - Binary labels (0=normal, 1=anomaly)
    """
    if not WFDB_AVAILABLE:
        raise ImportError(
            "wfdb package is required for MIT-BIH dataset. "
            "Install it with: pip install wfdb>=4.1.0"
        )
    
    data_path = Path(data_dir)
    
    # Download if requested and not exists
    if download and not data_path.exists():
        download_mitbih_dataset(str(data_path))
    
    if not data_path.exists():
        raise FileNotFoundError(
            f"MIT-BIH dataset not found at {data_path}. "
            "Please download from https://physionet.org/content/mitdb/1.0.0/"
        )
    
    # Default records (first 10 records for faster processing)
    if records is None:
        records = ['100', '101', '102', '103', '104', '105', '106', '107', '108', '109']
    
    print(f"Loading MIT-BIH records: {records}")
    
    all_beats = []
    all_labels = []
    
    for record_name in records:
        beats, labels = load_mitbih_record(str(data_path), record_name)
        if len(beats) > 0:
            all_beats.append(beats)
            all_labels.append(labels)
            print(f"  [OK] Record {record_name}: {len(beats)} beats ({np.sum(labels)} anomalies)")
    
    if len(all_beats) == 0:
        raise ValueError("No valid beats extracted from MIT-BIH dataset")
    
    # Concatenate all beats
    X = np.concatenate(all_beats, axis=0)
    y = np.concatenate(all_labels, axis=0)
    
    # Reshape to (samples, timesteps, features)
    X = X[..., None].astype("float32")
    
    print(f"\n[OK] Loaded {len(X)} total beats")
    print(f"  - Normal: {np.sum(y == 0)} ({np.mean(y == 0)*100:.1f}%)")
    print(f"  - Anomalies: {np.sum(y == 1)} ({np.mean(y == 1)*100:.1f}%)")
    
    return X, y


def load_mitbih_from_csv(csv_path: str) -> Tuple[np.ndarray, np.ndarray]:
    """
    Load preprocessed MIT-BIH data from CSV file.
    
    This is useful if you've already preprocessed the data.
    Expected format: CSV with columns [signal_0, signal_1, ..., signal_186, label]
    
    Args:
        csv_path: Path to CSV file.
        
    Returns:
        Tuple of (X, y) arrays.
    """
    import pandas as pd
    
    df = pd.read_csv(csv_path)
    
    # Assume last column is label
    y = df.iloc[:, -1].values.astype(int)
    X = df.iloc[:, :-1].values
    
    # Reshape to (samples, timesteps, features)
    X = X[..., None].astype("float32")
    
    print(f"[OK] Loaded {len(X)} samples from {csv_path}")
    print(f"  - Normal: {np.sum(y == 0)} ({np.mean(y == 0)*100:.1f}%)")
    print(f"  - Anomalies: {np.sum(y == 1)} ({np.mean(y == 1)*100:.1f}%)")
    
    return X, y


def prepare_mitbih_for_federated(
    X: np.ndarray,
    y: np.ndarray,
    test_ratio: float = 0.2,
    seed: int = 42
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Split MIT-BIH dataset into train and test sets.
    
    Args:
        X: Feature array.
        y: Label array.
        test_ratio: Proportion of data for testing.
        seed: Random seed.
        
    Returns:
        Tuple of (X_train, y_train, X_test, y_test).
    """
    np.random.seed(seed)
    
    # Shuffle indices
    indices = np.arange(len(X))
    np.random.shuffle(indices)
    
    # Split
    split_idx = int(len(X) * (1 - test_ratio))
    train_idx = indices[:split_idx]
    test_idx = indices[split_idx:]
    
    X_train, y_train = X[train_idx], y[train_idx]
    X_test, y_test = X[test_idx], y[test_idx]
    
    return X_train, y_train, X_test, y_test

