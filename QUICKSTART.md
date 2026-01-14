# Quick Start Guide

## Windows

```powershell
# Navigate to project directory
cd healthcare_bfdnn

# Create virtual environment
python -m venv venv

# Activate virtual environment
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the experiment
python main_bfdnn.py
```

## macOS / Linux

```bash
# Navigate to project directory
cd healthcare_bfdnn

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the experiment
python main_bfdnn.py
```

## Expected Output

After running, you should see:
- Training progress for each federated round
- Blockchain logging messages
- Final accuracy and metrics
- Generated plots in `results/` directory
- Blockchain log in `blockchain/block_log.txt`

## Troubleshooting

- **Import errors**: Make sure virtual environment is activated
- **TensorFlow errors**: Ensure TensorFlow 2.9+ is installed
- **Memory issues**: Reduce `num_samples` in `src/config.py`

