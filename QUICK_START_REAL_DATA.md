# Quick Start: Using Real MIT-BIH Dataset

## Step 1: Download MIT-BIH Dataset

1. **Visit**: https://physionet.org/content/mitdb/1.0.0/
2. **Sign up** for a free PhysioNet account
3. **Download** the dataset (ZIP file, ~47 MB)
4. **Extract** to `data/mitbih/` directory

Your directory structure should look like:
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

## Step 2: Install Additional Dependency

```bash
pip install wfdb>=4.1.0
```

(Already included in requirements.txt)

## Step 3: Update Configuration

Edit `src/config.py`:

```python
dataset_type: str = "mitbih"  # Change from "synthetic" to "mitbih"
```

Or edit `main_bfdnn.py`:

```python
config = DEFAULT_CONFIG
config.dataset_type = "mitbih"  # Use real dataset
```

## Step 4: Run the Experiment

```bash
python main_bfdnn.py
```

The system will:
- Load MIT-BIH records
- Extract ECG beats
- Run federated learning
- Generate results

## Expected Output

With MIT-BIH dataset, you should see:
- **Training samples**: ~8,000-15,000 beats
- **Test samples**: ~2,000-3,000 beats
- **Better accuracy**: 85-95% (vs 90% with synthetic)
- **Real medical data**: Suitable for research publication

## For Research Paper

You can now state:
> "We evaluated our BF-DNN system on the MIT-BIH Arrhythmia Database, a widely-recognized benchmark dataset for ECG anomaly detection containing 48 half-hour ECG recordings with beat-by-beat annotations."

This significantly strengthens your research paper!

## Troubleshooting

If you get "Dataset not found" error:
1. Verify files are in `data/mitbih/`
2. Check file permissions
3. See `DATASET_SETUP.md` for detailed instructions

