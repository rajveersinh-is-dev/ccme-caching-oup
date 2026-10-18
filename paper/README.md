# Manuscript Build and Source Instructions

This directory contains the complete LaTeX source and bibliography for the manuscript:
**"Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation"**  
**Author:** Rajveersinh Vishal Pardeshi  
**Target Journal:** *The Computer Journal* (Oxford University Press / BCS, Section A: Computer Science Theory, Methods and Tools)

---

## Files Included

- `main.tex`: Full scholarly manuscript source including formal proofs, mathematical formulations, algorithmic pseudocode, and empirical benchmark discussions.
- `references.bib`: Authoritative BibTeX database with complete bibliographic details and verified DOIs.
- `main.pdf`: Compiled camera-ready PDF document.

---

## Compilation Instructions

The document is designed to be compiled via `tectonic` or standard `pdflatex`:

### Option 1: Using Tectonic (Recommended)
```bash
tectonic paper/main.tex
```

### Option 2: Using standard pdfLaTeX and BibTeX
```bash
pdflatex paper/main.tex
bibtex paper/main
pdflatex paper/main.tex
pdflatex paper/main.tex
```
