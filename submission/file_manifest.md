# Submission File Manifest

**Target Journal:** *The Computer Journal* (Oxford University Press / BCS, Section A)  
**Submission Portal:** ScholarOne Manuscripts (`https://mc.manuscriptcentral.com/comjnl`)  
**Author:** Rajveersinh Vishal Pardeshi  
**Date:** October 2026  

---

## Complete Manifest of Submission and Artifact Files

| Relative File Path | File Purpose | Required / Optional | Expected Format | Current Status | Author Review Required? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `paper/main.pdf` | Primary camera-ready manuscript document including all proofs, algorithms, tables, figures, and references. | **Mandatory** | PDF (592 KB) | `COMPLETE & VERIFIED` | Yes (Inspect proof) |
| `paper/main.tex` | LaTeX manuscript source code. | Conditional / Supplementary | LaTeX (`.tex`) | `COMPLETE & VERIFIED` | Optional |
| `paper/references.bib` | Authoritative BibTeX database with verified DOIs. | Conditional / Supplementary | BibTeX (`.bib`) | `COMPLETE & VERIFIED` | Optional |
| `paper/README.md` | LaTeX compilation and build instructions. | Supplementary | Markdown | `COMPLETE` | No |
| `submission/cover_letter.md` | Formal submission cover letter to Editors-in-Chief. | **Mandatory** | Markdown / Text | `COMPLETE (With Placeholders)` | Yes (Insert email & sign) |
| `submission/portal_walkthrough.md` | Exhaustive field-by-field ScholarOne portal walkthrough. | Guidance | Markdown | `COMPLETE` | Yes (Follow steps) |
| `submission/author_input_register.md` | Register of outstanding author declarations and inputs. | Guidance | Markdown | `COMPLETE` | Yes (Provide inputs) |
| `submission/final_approval_checklist.md` | Pre-submission quality and integrity sign-off checklist. | Decision Gate | Markdown | `COMPLETE` | Yes (Final authorization) |
| `figures/fig1_noise_tradeoff.png` | Figure 1: Competitive Ratio vs. Prediction Noise. | Supplementary / Standalone | PNG (300 DPI) | `COMPLETE & VERIFIED` | Optional |
| `figures/fig2_switching_tracking.png` | Figure 2: Dynamic Predictor Tracking under $S=5$ Shifts. | Supplementary / Standalone | PNG (300 DPI) | `COMPLETE & VERIFIED` | Optional |
| `figures/fig3_latency_scaling.png` | Figure 3: High-Resolution Hardware Latency Scaling. | Supplementary / Standalone | PNG (300 DPI) | `COMPLETE & VERIFIED` | Optional |
| `results/experiment_results.json` | Raw numerical benchmark results and timing records. | Reproducibility | JSON | `COMPLETE & VERIFIED` | Optional |
| `results/benchmark_summary.md` | Formatted summary of all 4 experimental benchmarks. | Reproducibility | Markdown | `COMPLETE & VERIFIED` | Optional |
| `src/caching_engine.py` | Complete, verified Python 3.14 caching engine. | Source Code | Python 3.14 | `COMPLETE & VERIFIED` | Optional |
| `tests/test_caching.py` | Automated test suite verifying theoretical invariants (11/11 passing). | Quality Assurance | Pytest | `COMPLETE & VERIFIED` | Optional |
| `experiments/run_experiments.py` | Hardware performance counter benchmark execution script. | Benchmarking | Python 3.14 | `COMPLETE & VERIFIED` | Optional |
| `README.md` | Project overview, reproduction guide, and citation information. | Repository Root | Markdown | `COMPLETE` | Optional |
| `CITATION.cff` | Citation File Format metadata for scholarly citation. | Metadata | CFF (YAML) | `COMPLETE` | Optional |
| `LICENSE` | Open-source MIT License for code reproduction. | Legal | Text | `COMPLETE` | Optional |
| `.gitignore` | Git exclusions for Python bytecode, LaTeX cache, and temporary files. | Version Control | Text | `COMPLETE` | Optional |
