"""
Federated Learning Training Module
Implements federated averaging with blockchain logging
"""

import numpy as np
import tensorflow as tf
import time
from typing import Dict, List, Tuple, Optional

from src.model_cnn import create_cnn_model
from src.blockchain_logger import log_to_blockchain, get_blockchain_stats
from src.utils import (
    simulate_dataset, save_model_weights, ensure_dirs,
    calculate_model_size_mb, split_data_among_clients
)
from src.dataset_loader import (
    load_mitbih_dataset, prepare_mitbih_for_federated
)


def average_weights(weight_list: List[List[np.ndarray]]) -> List[np.ndarray]:
    """
    Federated averaging: average weights from multiple clients.
    
    Args:
        weight_list: List of weight lists, one per client.
        
    Returns:
        Averaged weights as a list of numpy arrays.
    """
    if not weight_list:
        raise ValueError("weight_list cannot be empty")
    
    avg = []
    for weights in zip(*weight_list):
        avg.append(np.mean(weights, axis=0))
    
    return avg


def client_update(
    model: tf.keras.Model,
    x: np.ndarray,
    y: np.ndarray,
    epochs: int = 1,
    batch_size: int = 32,
    verbose: int = 0
) -> List[np.ndarray]:
    """
    Perform local training on a client's data.
    
    Args:
        model: Keras model to train.
        x: Training features.
        y: Training labels.
        epochs: Number of training epochs.
        batch_size: Batch size for training.
        verbose: Verbosity level (0=silent, 1=progress).
        
    Returns:
        Updated model weights.
    """
    model.fit(x, y, epochs=epochs, batch_size=batch_size, verbose=verbose)
    return model.get_weights()


def evaluate_global(
    model: tf.keras.Model,
    x_test: np.ndarray,
    y_test: np.ndarray
) -> Tuple[float, float, float, float]:
    """
    Evaluate the global model on test data.
    
    Args:
        model: Keras model to evaluate.
        x_test: Test features.
        y_test: Test labels.
        
    Returns:
        Tuple of (loss, accuracy, precision, recall).
    """
    results = model.evaluate(x_test, y_test, verbose=0)
    
    # Extract metrics (order: loss, accuracy, precision, recall)
    loss = results[0]
    accuracy = results[1] if len(results) > 1 else 0.0
    precision = results[2] if len(results) > 2 else 0.0
    recall = results[3] if len(results) > 3 else 0.0
    
    return loss, accuracy, precision, recall


def run_simulation(
    num_clients: int = 3,
    rounds: int = 5,
    epochs_per_client: int = 1,
    batch_size: int = 32,
    dataset_type: str = "mitbih",  # "synthetic" or "mitbih"
    num_samples: int = 1500,  # For synthetic
    test_samples: int = 300,  # For synthetic
    test_ratio: float = 0.2,  # For real datasets
    anomaly_ratio: float = 0.1,  # For synthetic
    mitbih_data_dir: str = "data/mitbih",
    mitbih_records: Optional[list] = None,
    seed: int = 42
) -> Dict[str, List]:
    """
    Run a complete federated learning simulation with blockchain logging.
    
    Args:
        num_clients: Number of federated clients.
        rounds: Number of federated learning rounds.
        epochs_per_client: Number of local training epochs per client per round.
        num_samples: Total number of training samples to generate.
        test_samples: Number of test samples to generate.
        batch_size: Batch size for client training.
        anomaly_ratio: Ratio of anomalous samples in dataset.
        seed: Random seed for reproducibility.
        
    Returns:
        Dictionary containing training history with keys:
        - round: List of round numbers
        - accuracy: List of test accuracies
        - precision: List of test precisions
        - recall: List of test recalls
        - loss: List of test losses
        - comm_cost_mb: List of communication costs per round
        - round_time: List of time taken per round
    """
    ensure_dirs()
    
    print("=" * 60)
    print("BF-DNN Federated Learning Simulation")
    print("=" * 60)
    print(f"Configuration:")
    print(f"  - Dataset: {dataset_type.upper()}")
    print(f"  - Clients: {num_clients}")
    print(f"  - Rounds: {rounds}")
    print(f"  - Epochs per client: {epochs_per_client}")
    print("=" * 60)
    
    # Load datasets
    if dataset_type.lower() == "synthetic":
        print("\n[1/4] Generating synthetic dataset...")
        X, y = simulate_dataset(num_samples=num_samples, anomaly_ratio=anomaly_ratio, seed=seed)
        X_test, y_test = simulate_dataset(num_samples=test_samples, anomaly_ratio=anomaly_ratio, seed=999)
        print(f"  - Training set: {X.shape[0]} samples")
        print(f"  - Test set: {X_test.shape[0]} samples")
        print(f"  - Anomaly ratio: {np.mean(y) * 100:.1f}%")
    elif dataset_type.lower() == "mitbih":
        print("\n[1/4] Loading MIT-BIH Arrhythmia Database...")
        try:
            X_full, y_full = load_mitbih_dataset(
                data_dir=mitbih_data_dir,
                records=mitbih_records,
                download=False
            )
            X, y, X_test, y_test = prepare_mitbih_for_federated(
                X_full, y_full, test_ratio=test_ratio, seed=seed
            )
            print(f"  - Training set: {X.shape[0]} samples")
            print(f"  - Test set: {X_test.shape[0]} samples")
            print(f"  - Training anomaly ratio: {np.mean(y) * 100:.1f}%")
            print(f"  - Test anomaly ratio: {np.mean(y_test) * 100:.1f}%")
        except FileNotFoundError as e:
            print(f"\n[ERROR] Error: {e}")
            print("\nTo use MIT-BIH dataset:")
            print("1. Visit: https://physionet.org/content/mitdb/1.0.0/")
            print("2. Sign up for a free account")
            print("3. Download the dataset")
            print(f"4. Extract to: {mitbih_data_dir}")
            print("\nAlternatively, use synthetic data by setting dataset_type='synthetic'")
            raise
    else:
        raise ValueError(f"Unknown dataset_type: {dataset_type}. Use 'synthetic' or 'mitbih'")
    
    # Split data among clients
    print("\n[2/4] Splitting data among clients...")
    splits_X, splits_y = split_data_among_clients(X, y, num_clients, shuffle=True, seed=seed)
    for i, (sx, sy) in enumerate(zip(splits_X, splits_y)):
        print(f"  - Client {i}: {len(sx)} samples ({np.mean(sy) * 100:.1f}% anomalies)")
    
    # Initialize global model
    print("\n[3/4] Initializing global model...")
    input_shape = (X.shape[1], X.shape[2])
    global_model = create_cnn_model(input_shape=input_shape)
    global_weights = global_model.get_weights()
    
    # Calculate model size for communication cost estimation
    approx_model_size_mb = calculate_model_size_mb(global_weights)
    print(f"  - Model size: {approx_model_size_mb:.3f} MB")
    print(f"  - Input shape: {input_shape}")
    
    # Initialize history tracking
    history = {
        "round": [],
        "accuracy": [],
        "precision": [],
        "recall": [],
        "loss": [],
        "comm_cost_mb": [],
        "round_time": []
    }
    
    # Federated learning rounds
    print("\n[4/4] Starting federated learning rounds...")
    print("-" * 60)
    
    for r in range(1, rounds + 1):
        round_start = time.time()
        
        # Client updates
        client_weights = []
        for c in range(num_clients):
            # Create fresh model with global weights
            model = create_cnn_model(input_shape=input_shape)
            model.set_weights(global_weights)
            
            # Local training
            w = client_update(
                model, splits_X[c], splits_y[c],
                epochs=epochs_per_client,
                batch_size=batch_size,
                verbose=0
            )
            client_weights.append(w)
            
            # Log client update to blockchain
            log_to_blockchain(
                w,
                round_num=r,
                node_id=f"client_{c}",
                additional_metadata={
                    "samples": int(len(splits_X[c])),
                    "local_epochs": epochs_per_client
                }
            )
        
        # Federated averaging
        new_global = average_weights(client_weights)
        global_weights = new_global
        global_model.set_weights(global_weights)
        
        # Log aggregator update
        log_to_blockchain(
            global_weights,
            round_num=r,
            node_id="aggregator",
            additional_metadata={"num_clients": num_clients}
        )
        
        # Evaluate global model
        loss, acc, prec, rec = evaluate_global(global_model, X_test, y_test)
        
        # Calculate communication cost
        # Model size * num_clients (uploads) + blockchain transaction overhead
        blockchain_tx_mb = 0.1  # Estimated overhead per transaction
        comm_cost_mb = (
            approx_model_size_mb * num_clients +  # Client uploads
            (num_clients + 1) * blockchain_tx_mb  # Blockchain transactions
        )
        
        round_time = time.time() - round_start
        
        # Record history
        history["round"].append(r)
        history["accuracy"].append(float(acc) * 100)
        history["precision"].append(float(prec) * 100)
        history["recall"].append(float(rec) * 100)
        history["loss"].append(float(loss))
        history["comm_cost_mb"].append(comm_cost_mb)
        history["round_time"].append(round_time)
        
        # Print progress
        print(f"Round {r}/{rounds} | "
              f"Acc: {acc*100:.2f}% | "
              f"Prec: {prec*100:.2f}% | "
              f"Rec: {rec*100:.2f}% | "
              f"Loss: {loss:.4f} | "
              f"Comm: {comm_cost_mb:.2f} MB | "
              f"Time: {round_time:.2f}s")
    
    print("-" * 60)
    
    # Save final model
    save_model_weights(global_weights, "models/global_weights.pkl")
    print(f"\n[OK] Global model saved to models/global_weights.pkl")
    
    # Print blockchain statistics
    stats = get_blockchain_stats()
    print(f"[OK] Blockchain log: {stats['total_entries']} entries across {stats['rounds']} rounds")
    
    return history

