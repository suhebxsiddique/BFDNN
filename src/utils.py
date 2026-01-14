"""
Utility Functions for Data Handling and File Operations
"""

import numpy as np
from pathlib import Path
import pickle
from typing import Tuple, Optional
import os


def ensure_dirs() -> None:
    """Create necessary directories if they don't exist."""
    Path("data").mkdir(exist_ok=True)
    Path("models").mkdir(exist_ok=True)
    Path("blockchain").mkdir(exist_ok=True)
    Path("results").mkdir(exist_ok=True)


def save_model_weights(weights: list, path: str) -> None:
    """
    Save model weights to a pickle file.
    
    Args:
        weights: List of numpy arrays representing model weights.
        path: File path where weights will be saved.
    """
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    with open(path, "wb") as f:
        pickle.dump([w.tolist() for w in weights], f)


def load_model_weights(path: str) -> list:
    """
    Load model weights from a pickle file.
    
    Args:
        path: File path from which weights will be loaded.
        
    Returns:
        List of numpy arrays representing model weights.
    """
    with open(path, "rb") as f:
        arrs = pickle.load(f)
    return [np.array(a) for a in arrs]


def simulate_dataset(
    num_samples: int = 2000,
    seq_len: int = 187,
    anomaly_ratio: float = 0.1,
    seed: int = 42
) -> Tuple[np.ndarray, np.ndarray]:
    """
    Create a synthetic ECG-like dataset for quick experimentation.
    
    Generates time-series data with:
    - Normal samples: sinusoidal patterns with noise
    - Anomalous samples: normal patterns with added spikes
    
    Args:
        num_samples: Total number of samples to generate.
        seq_len: Length of each time-series sequence.
        anomaly_ratio: Proportion of samples that should be anomalous (0-1).
        seed: Random seed for reproducibility.
        
    Returns:
        Tuple of (X, y) where:
        - X: Array of shape (num_samples, seq_len, 1) with float32 dtype
        - y: Array of shape (num_samples,) with binary labels (0=normal, 1=anomaly)
    """
    np.random.seed(seed)
    
    # Initialize with random noise
    X = np.random.normal(0, 1, size=(num_samples, seq_len))
    
    # Add sinusoidal patterns for normal samples
    for i in range(num_samples):
        freq = 1 + 0.1 * np.random.randn()
        phase = np.random.rand() * 2 * np.pi
        X[i] += 0.5 * np.sin(np.linspace(0, 2 * np.pi * freq, seq_len) + phase)
    
    # Initialize labels (all normal initially)
    y = np.zeros(num_samples, dtype=int)
    
    # Mark anomalies by adding spikes
    n_anom = int(num_samples * anomaly_ratio)
    anom_idx = np.random.choice(num_samples, n_anom, replace=False)
    
    for idx in anom_idx:
        spike_pos = np.random.randint(0, seq_len - 3)
        spike_magnitude = np.random.uniform(5, 10)
        X[idx, spike_pos:spike_pos+3] += spike_magnitude
        y[idx] = 1
    
    # Reshape to (samples, timesteps, features)
    X = X[..., None].astype("float32")
    
    return X, y


def calculate_model_size_mb(weights: list) -> float:
    """
    Calculate the size of model weights in megabytes.
    
    Args:
        weights: List of numpy arrays representing model weights.
        
    Returns:
        Size in megabytes (float).
    """
    total_size_bytes = sum(w.size * w.itemsize for w in weights)
    return total_size_bytes / (1024 * 1024)


def split_data_among_clients(
    X: np.ndarray,
    y: np.ndarray,
    num_clients: int,
    shuffle: bool = True,
    seed: Optional[int] = None
) -> Tuple[list, list]:
    """
    Split dataset among multiple clients for federated learning.
    
    Args:
        X: Feature array.
        y: Label array.
        num_clients: Number of clients to split data among.
        shuffle: Whether to shuffle data before splitting.
        seed: Random seed for shuffling.
        
    Returns:
        Tuple of (splits_X, splits_y) where each is a list of arrays.
    """
    if seed is not None:
        np.random.seed(seed)
    
    indices = np.arange(len(X))
    if shuffle:
        np.random.shuffle(indices)
    
    X_shuffled = X[indices]
    y_shuffled = y[indices]
    
    splits_X = np.array_split(X_shuffled, num_clients)
    splits_y = np.array_split(y_shuffled, num_clients)
    
    return splits_X, splits_y

