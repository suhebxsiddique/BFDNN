# How to Generate PDF from LaTeX Paper

This guide shows you multiple ways to convert `CONFERENCE_PAPER.tex` to PDF.

---

## Method 1: Online LaTeX Compiler (Easiest - Recommended for Beginners) ⭐

### Option A: Overleaf (Best Choice)

1. **Go to Overleaf**: https://www.overleaf.com/
2. **Sign up** (free account)
3. **Create New Project** → Upload Project
4. **Upload these files**:
   - `CONFERENCE_PAPER.tex`
   - `REFERENCES.bib`
5. **Click "Recompile"** button
6. **Download PDF** from the right panel

**Advantages:**
- ✅ No installation needed
- ✅ Works on any computer
- ✅ Automatic compilation
- ✅ Real-time preview
- ✅ Free for basic use

### Option B: ShareLaTeX (Alternative)

1. Go to: https://www.sharelatex.com/
2. Similar process to Overleaf

---

## Method 2: Install LaTeX Locally (For Advanced Users)

### Windows:

1. **Download MiKTeX**:
   - Visit: https://miktex.org/download
   - Download and install MiKTeX

2. **Open Command Prompt** (PowerShell or CMD)

3. **Navigate to your project folder**:
   ```cmd
   cd "C:\Users\Suheb Siddique\Desktop\Blockchain\healthcare_bfdnn"
   ```

4. **Compile the LaTeX file**:
   ```cmd
   pdflatex CONFERENCE_PAPER.tex
   bibtex CONFERENCE_PAPER
   pdflatex CONFERENCE_PAPER.tex
   pdflatex CONFERENCE_PAPER.tex
   ```

5. **Find the PDF**: `CONFERENCE_PAPER.pdf` will be created in the same folder

### Linux:

1. **Install LaTeX**:
   ```bash
   sudo apt-get update
   sudo apt-get install texlive-full
   ```

2. **Navigate to project folder**:
   ```bash
   cd ~/Desktop/Blockchain/healthcare_bfdnn
   ```

3. **Compile**:
   ```bash
   pdflatex CONFERENCE_PAPER.tex
   bibtex CONFERENCE_PAPER
   pdflatex CONFERENCE_PAPER.tex
   pdflatex CONFERENCE_PAPER.tex
   ```

### macOS:

1. **Download MacTeX**:
   - Visit: https://www.tug.org/mactex/
   - Download and install (large file ~4GB)

2. **Open Terminal**

3. **Navigate and compile** (same as Linux)

---

## Method 3: Using LaTeX Editor (User-Friendly)

### TeXstudio (Recommended Editor):

1. **Download TeXstudio**:
   - Windows/Linux: https://www.texstudio.org/
   - macOS: Available via Homebrew

2. **Open** `CONFERENCE_PAPER.tex` in TeXstudio

3. **Click "Build & View"** button (F5)

4. **PDF will open automatically**

**Other LaTeX Editors:**
- TeXmaker
- TeXworks
- VS Code with LaTeX Workshop extension

---

## Method 4: Convert from Markdown (Alternative)

If LaTeX is too complicated, you can use the Markdown version:

### Using Pandoc:

1. **Install Pandoc**: https://pandoc.org/installing.html

2. **Convert to PDF**:
   ```bash
   pandoc CONFERENCE_PAPER.md -o CONFERENCE_PAPER.pdf --pdf-engine=xelatex
   ```

### Using Online Converters:

1. **Dillinger.io**: https://dillinger.io/
   - Paste Markdown content
   - Export as PDF

2. **Markdown to PDF**: https://www.markdowntopdf.com/
   - Upload `CONFERENCE_PAPER.md`
   - Download PDF

**Note**: Markdown version won't have IEEE formatting, but it's readable.

---

## Quick Command Reference

### Full Compilation Sequence:
```bash
# Step 1: First compilation
pdflatex CONFERENCE_PAPER.tex

# Step 2: Process bibliography
bibtex CONFERENCE_PAPER

# Step 3: Second compilation (to include citations)
pdflatex CONFERENCE_PAPER.tex

# Step 4: Third compilation (to resolve all references)
pdflatex CONFERENCE_PAPER.tex
```

### One-Line Script (Windows):
```cmd
pdflatex CONFERENCE_PAPER.tex && bibtex CONFERENCE_PAPER && pdflatex CONFERENCE_PAPER.tex && pdflatex CONFERENCE_PAPER.tex
```

### One-Line Script (Linux/macOS):
```bash
pdflatex CONFERENCE_PAPER.tex && bibtex CONFERENCE_PAPER && pdflatex CONFERENCE_PAPER.tex && pdflatex CONFERENCE_PAPER.tex
```

---

## Troubleshooting

### Problem: "pdflatex: command not found"
**Solution**: LaTeX is not installed. Use Method 1 (Overleaf) instead.

### Problem: "Missing packages" error
**Solution**: 
- Overleaf: Packages install automatically
- Local: Install missing packages via package manager

### Problem: "Bibliography not showing"
**Solution**: Make sure you run `bibtex` command between pdflatex compilations.

### Problem: "Figure not found" error
**Solution**: Comment out figure references if you haven't created figures yet:
```latex
% \begin{figure}...\end{figure}
```

### Problem: PDF looks wrong
**Solution**: 
- Make sure you have IEEE template files (usually auto-downloaded)
- Check that all packages are installed

---

## Recommended Approach for You

**If you're new to LaTeX**: Use **Method 1 (Overleaf)** - it's the easiest!

**Steps:**
1. Go to https://www.overleaf.com/
2. Sign up (free)
3. Upload `CONFERENCE_PAPER.tex` and `REFERENCES.bib`
4. Click "Recompile"
5. Download PDF

**That's it!** ✅

---

## What You'll Get

After compilation, you'll have:
- `CONFERENCE_PAPER.pdf` - Your final paper in PDF format
- Ready for submission to conferences!

---

## Need Help?

If you encounter any issues:
1. Check the error messages in the compilation log
2. Try using Overleaf (Method 1) - it's more user-friendly
3. Make sure both `.tex` and `.bib` files are in the same folder

---

**Good luck!** 🚀

