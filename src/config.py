"""
Configuration Management for BF-DNN Experiments
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class ExperimentConfig:
    """Configuration class for federated learning experiments."""
    
    # Federated learning parameters
    num_clients: int = 3
    rounds: int = 5
    epochs_per_client: int = 1
    batch_size: int = 32
    
    # Dataset parameters
    dataset_type: str = "mitbih"  # "synthetic" or "mitbih" - using real MIT-BIH dataset
    num_samples: int = 1500  # Only used for synthetic
    test_samples: int = 300  # Only used for synthetic
    seq_len: int = 187
    anomaly_ratio: float = 0.1  # Only used for synthetic
    test_ratio: float = 0.2  # For real datasets
    mitbih_data_dir: str = "data/mitbih"
    mitbih_records: Optional[list] = None  # None = use default records
    
    # Reproducibility
    seed: int = 42
    
    # Model parameters
    input_shape: Optional[tuple] = None  # Will be set automatically
    
    # Blockchain parameters
    blockchain_tx_overhead_mb: float = 0.1
    
    # Paths
    data_dir: str = "data"
    models_dir: str = "models"
    blockchain_dir: str = "blockchain"
    results_dir: str = "results"
    
    def __post_init__(self):
        """Set default input_shape if not provided."""
        if self.input_shape is None:
            self.input_shape = (self.seq_len, 1)


# Default configuration
DEFAULT_CONFIG = ExperimentConfig()

