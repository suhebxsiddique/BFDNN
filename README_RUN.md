# BF-DNN: Blockchain-Federated Deep Neural Network
## Healthcare Anomaly Detection System

A research prototype implementing federated learning with blockchain-style logging for healthcare anomaly detection. This system simulates federated averaging across multiple clients while maintaining an immutable log of model updates.

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Outputs](#outputs)
- [Methodology](#methodology)
- [Research Applications](#research-applications)

---

## 🎯 Overview

This project implements a **Blockchain-Federated Deep Neural Network (BF-DNN)** system for healthcare anomaly detection. It combines:

- **Federated Learning**: Distributed training across multiple clients without sharing raw data
- **Blockchain Logging**: Immutable record of model updates with cryptographic hashing
- **Communication Cost Tracking**: Analysis of bandwidth requirements
- **1D CNN Architecture**: Deep learning model for time-series medical data (e.g., ECG signals)

---

## ✨ Features

- ✅ Simulated federated learning with configurable clients and rounds
- ✅ Blockchain-style logging with SHA-256 hashing
- ✅ Communication cost calculation and visualization
- ✅ Comprehensive metrics tracking (accuracy, precision, recall, loss)
- ✅ **Real MIT-BIH Arrhythmia Database support** (standard research benchmark)
- ✅ Synthetic ECG-like dataset generation for quick experimentation
- ✅ Experiment configuration management
- ✅ Detailed results visualization and reporting

---

## 📁 Project Structure

```
healthcare_bfdnn/
├── data/                  # Dataset directory (optional)
├── models/                # Saved model weights
├── blockchain/            # Blockchain log files
│   └── block_log.txt     # Immutable log of model updates
├── results/               # Experiment results and visualizations
│   ├── history.json      # Training history
│   ├── accuracy.png      # Accuracy plot
│   ├── comm_cost.png     # Communication cost plot
│   ├── metrics_overview.png
│   └── experiment_report.json
├── src/                   # Source code
│   ├── model_cnn.py      # CNN model architecture
│   ├── blockchain_logger.py  # Blockchain logging utilities
│   ├── train_federated.py    # Federated learning training
│   ├── utils.py          # Utility functions
│   └── config.py         # Configuration management
├── main_bfdnn.py         # Main entry point
├── requirements.txt      # Python dependencies
└── README_RUN.md         # This file
```

---

## 🚀 Installation

### Windows

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### macOS / Linux

```bash
# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

---

## 💻 Usage

### Basic Execution

After installation, simply run:

```bash
python main_bfdnn.py
```

This will:
1. Generate synthetic ECG-like training data
2. Split data among multiple clients
3. Run federated learning rounds
4. Log all updates to blockchain
5. Generate visualizations and reports

### Custom Configuration

Modify `src/config.py` or edit `main_bfdnn.py` to change experiment parameters:

```python
from src.config import ExperimentConfig

config = ExperimentConfig(
    num_clients=5,        # Number of federated clients
    rounds=10,            # Number of federated rounds
    epochs_per_client=2,  # Local training epochs
    num_samples=2000,     # Training samples
    anomaly_ratio=0.15    # Anomaly percentage
)
```

---

## ⚙️ Configuration

Key parameters in `src/config.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `num_clients` | 3 | Number of federated learning clients |
| `rounds` | 5 | Number of federated learning rounds |
| `epochs_per_client` | 1 | Local training epochs per client |
| `batch_size` | 32 | Training batch size |
| `num_samples` | 1500 | Total training samples |
| `test_samples` | 300 | Test set size |
| `anomaly_ratio` | 0.1 | Proportion of anomalous samples |
| `seed` | 42 | Random seed for reproducibility |

---

## 📊 Outputs

After running, check the following directories:

### Results (`results/`)

- **`history.json`**: Complete training history with all metrics
- **`experiment_report.json`**: Comprehensive experiment report
- **`experiment_summary.txt`**: Human-readable summary
- **`accuracy.png`**: Accuracy progression plot
- **`comm_cost.png`**: Communication cost per round
- **`metrics_overview.png`**: Multi-metric visualization
- **`cumulative_comm_cost.png`**: Cumulative communication cost

### Blockchain (`blockchain/`)

- **`block_log.txt`**: Immutable log of all model updates
  - Each line is a JSON entry with:
    - Round number
    - Node identifier (client or aggregator)
    - Timestamp
    - Model hash (SHA-256)
    - Additional metadata

### Models (`models/`)

- **`global_weights.pkl`**: Final aggregated model weights

---

## 🔬 Methodology

### Federated Learning Process

1. **Initialization**: Global model initialized with random weights
2. **Client Training**: Each client trains locally on their data subset
3. **Weight Aggregation**: Federated averaging combines client updates
4. **Blockchain Logging**: All updates logged with cryptographic hashes
5. **Evaluation**: Global model evaluated on test set
6. **Iteration**: Process repeats for specified rounds

### Blockchain Logging

- Each model update is hashed using SHA-256
- Hash computed from first 3 weight arrays (balance of uniqueness and performance)
- Entries include round number, node ID, timestamp, and model hash
- Log file is append-only, simulating blockchain immutability

### Communication Cost

Calculated per round as:
```
Comm Cost = (Model Size × Num Clients) + (Blockchain TX Overhead × Num Transactions)
```

Where:
- Model Size: Size of weight arrays in MB
- Blockchain TX Overhead: Estimated 0.1 MB per transaction

---

## 📚 Research Applications

This prototype is suitable for:

- **IEEE/Scopus Conference Papers**: Demonstrates federated learning with blockchain integration
- **Healthcare AI Research**: Privacy-preserving anomaly detection
- **Distributed Systems**: Communication cost analysis
- **Blockchain Applications**: Immutable logging for ML models
- **Federated Learning**: Baseline implementation for comparison studies

### Potential Extensions

- Integration with real blockchain (Ethereum, Hyperledger)
- Flower framework for real federated learning
- Real ECG datasets (MIT-BIH, PhysioNet)
- Differential privacy mechanisms
- Secure aggregation protocols
- Multi-class classification
- Cross-device federated learning

---

## 🔧 Using Real Datasets

### MIT-BIH Arrhythmia Database (Recommended for Research)

The project now supports the **MIT-BIH Arrhythmia Database**, a standard benchmark for ECG anomaly detection.

**Quick Setup:**
1. Download from: https://physionet.org/content/mitdb/1.0.0/ (free account required)
2. Extract to `data/mitbih/` directory
3. Change `dataset_type` to `"mitbih"` in `src/config.py`
4. Run: `python main_bfdnn.py`

**Detailed instructions:** See `DATASET_SETUP.md` and `QUICK_START_REAL_DATA.md`

**Why MIT-BIH?**
- ✅ Widely recognized benchmark dataset
- ✅ Real medical ECG data
- ✅ Suitable for research publication
- ✅ 48 half-hour recordings with annotations
- ✅ Standard for comparing ECG classification methods

### Using Custom Datasets

To use your own preprocessed data:

1. Place data in `data/` directory (CSV or numpy format)
2. Modify `src/dataset_loader.py` to add a custom loader
3. Update `src/train_federated.py` to use your loader

Example structure:
```python
def load_custom_dataset(data_path):
    # Load your data (CSV, numpy, etc.)
    X, y = ...  # Your loading logic
    return X, y
```

---

## 📝 Notes

- **Synthetic Data**: Current implementation uses synthetic ECG-like data for quick experimentation
- **Simulated Blockchain**: Blockchain is simulated via file-based logging (not a real blockchain network)
- **Reproducibility**: Set `seed` parameter for reproducible results
- **Performance**: Model size and communication costs are approximations

---

## 🐛 Troubleshooting

### Import Errors
- Ensure virtual environment is activated
- Verify all dependencies are installed: `pip install -r requirements.txt`

### Memory Issues
- Reduce `num_samples` or `batch_size` in configuration
- Use fewer clients or rounds

### Missing Directories
- Directories are created automatically, but ensure write permissions

---

## 📄 License

This is a research prototype. Use appropriately for academic/research purposes.

---

## 👥 Citation

If using this code in research, please cite:

```
BF-DNN: Blockchain-Federated Deep Neural Network for Healthcare Anomaly Detection
[Your Name/Institution]
[Conference/Journal Name]
[Year]
```

---

## 📧 Contact

For questions or issues, please refer to your research team or create an issue in the repository.

---

**Last Updated**: 2024

