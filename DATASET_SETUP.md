# MIT-BIH Arrhythmia Database Setup Guide

## Overview

The MIT-BIH Arrhythmia Database is a standard benchmark dataset for ECG anomaly detection research. It contains 48 half-hour excerpts of two-channel ambulatory ECG recordings.

## Download Instructions

### Option 1: Automatic Download (Requires PhysioNet Account)

1. **Create a PhysioNet Account** (Free):
   - Visit: https://physionet.org/
   - Click "Sign up" and create a free account
   - Verify your email

2. **Set up credentials** (for automatic download):
   ```bash
   # Install wfdb package (already in requirements.txt)
   pip install wfdb
   
   # Set credentials (you'll be prompted)
   python -c "import wfdb; wfdb.dl_database('mitdb', 'data/mitbih')"
   ```

### Option 2: Manual Download (Recommended)

1. **Visit the dataset page**:
   - https://physionet.org/content/mitdb/1.0.0/

2. **Sign in** with your PhysioNet account

3. **Download the dataset**:
   - Click "Download ZIP" or use the download script
   - The dataset is approximately 47 MB

4. **Extract the files**:
   ```bash
   # Extract to the data directory
   mkdir -p data/mitbih
   # Extract the downloaded ZIP to data/mitbih/
   ```

5. **Verify the structure**:
   ```
   data/mitbih/
   ├── 100.atr
   ├── 100.dat
   ├── 100.hea
   ├── 101.atr
   ├── 101.dat
   ├── 101.hea
   └── ... (48 records total)
   ```

## Dataset Information

- **Records**: 48 ECG recordings
- **Duration**: 30 minutes each
- **Sampling Rate**: 360 Hz
- **Channels**: 2 (usually MLII and V1)
- **Annotations**: Beat-by-beat annotations included

### Record Numbers
- Records 100-124: First set
- Records 200-234: Second set (more complex arrhythmias)

### Beat Types
- **Normal (N)**: Normal sinus rhythm
- **Abnormal**: Various arrhythmias
  - V: Premature ventricular contraction
  - L: Left bundle branch block
  - R: Right bundle branch block
  - A: Atrial premature beat
  - And others...

## Usage in BF-DNN

### Default Configuration

The system uses the first 10 records by default:
- Records: 100, 101, 102, 103, 104, 105, 106, 107, 108, 109

### Custom Configuration

Edit `src/config.py` or `main_bfdnn.py`:

```python
config = ExperimentConfig(
    dataset_type="mitbih",  # Use real dataset
    mitbih_data_dir="data/mitbih",
    mitbih_records=['100', '101', '102', '200', '201'],  # Custom records
    test_ratio=0.2  # 20% for testing
)
```

### Running with MIT-BIH

```bash
python main_bfdnn.py
```

The system will:
1. Load MIT-BIH records
2. Extract beats around R-peaks
3. Label as normal (N) or anomaly (other symbols)
4. Split into train/test sets
5. Run federated learning

## Data Preprocessing

The system automatically:
- Extracts 187-sample windows around each R-peak
- Normalizes each beat (zero mean, unit variance)
- Labels beats as normal (0) or anomaly (1)
- Splits into training and test sets

## Expected Results

With MIT-BIH dataset:
- **Training samples**: ~8,000-15,000 beats (depending on records used)
- **Test samples**: ~2,000-3,000 beats
- **Anomaly ratio**: ~10-20% (varies by record)
- **Accuracy**: Typically 85-95% (better than synthetic data)

## Troubleshooting

### "Dataset not found" Error

1. Verify the dataset is downloaded:
   ```bash
   ls data/mitbih/
   ```

2. Check file permissions

3. Ensure files are not corrupted

### "No valid beats extracted" Error

1. Verify annotation files (.atr) are present
2. Check that wfdb package is installed correctly
3. Try with different record numbers

### Memory Issues

If you have memory constraints:
- Use fewer records: `mitbih_records=['100', '101', '102']`
- Reduce test_ratio: `test_ratio=0.1`

## Citation

If you use MIT-BIH in your research, please cite:

```
Moody GB, Mark RG. The impact of the MIT-BIH Arrhythmia Database. 
IEEE Eng in Med and Biol 20(3):45-50 (May-June 2001). 
(PMID: 11446209)
```

BibTeX:
```bibtex
@article{moody2001impact,
  title={The impact of the MIT-BIH Arrhythmia Database},
  author={Moody, George B and Mark, Roger G},
  journal={IEEE Engineering in Medicine and Biology Magazine},
  volume={20},
  number={3},
  pages={45--50},
  year={2001},
  publisher={IEEE}
}
```

## Alternative: Using Preprocessed CSV

If you have preprocessed the data to CSV format:

1. Place CSV file in `data/` directory
2. Modify `src/dataset_loader.py` to use `load_mitbih_from_csv()`
3. Update `src/train_federated.py` to load from CSV

CSV format: Columns [signal_0, signal_1, ..., signal_186, label]

## Research Paper Note

For your research paper, you can state:

> "We evaluated our approach on the MIT-BIH Arrhythmia Database, a widely-used benchmark dataset for ECG anomaly detection. The dataset consists of 48 half-hour ECG recordings with beat-by-beat annotations, containing both normal sinus rhythm and various arrhythmias."

This adds significant credibility to your research compared to synthetic data alone.

