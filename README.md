# Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)

[![Tests](https://img.shields.io/badge/pytest-11%20passed-brightgreen.svg)]()
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Target Journal](https://img.shields.io/badge/Target%20Journal-The%20Computer%20Journal%20(OUP)-teal.svg)](https://academic.oup.com/comjnl)
[![PDF](https://img.shields.io/badge/Manuscript-PDF%20Compiled%20(592%20KB)-red.svg)](paper/main.pdf)

> **Manuscript Title:** Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation  
> **Author:** Rajveersinh Vishal Pardeshi (Independent Researcher)  
> **Target Venue:** *The Computer Journal* (Oxford University Press / BCS, Section A: Computer Science Theory, Methods and Tools)  
> **Publishing Route:** Standard Hybrid Subscription Route (**Verified $0.00 Mandatory Author Fees / Zero APC**)  

---

## 1. Executive Summary & Research Contribution

Online caching (paging) is one of the classic problems of competitive analysis. While learning-augmented caching algorithms demonstrate that machine-learned predictions can surpass traditional worst-case lower bounds ($k$ for deterministic algorithms, $H_k \approx \ln k$ for randomized algorithms), existing frameworks exhibit critical limitations:
1. They assume single uncalibrated predictors without confidence scores.
2. They evaluate competitiveness solely against the single best static predictor in hindsight, failing on non-stationary traces where optimal predictor identities shift across workload phases.
3. They rely on expensive continuous fractional potential rounding ($\mathcal{O}(M \cdot k)$ per request), preventing line-rate hardware or low-latency systems deployment.

This repository implements and validates the **Confidence-Discounted Eviction Barrier (CDEB)** algorithm and its randomized variant **RandCCME**, achieving:
- **1-Consistency:** Matches Bélády's optimal offline faults when advice is accurate ($\text{Cost} = \text{OPT}$).
- **$k$-Robustness:** Guarantees worst-case safety under arbitrary adversarial advice ($\text{Cost} \le \mathcal{O}(k \cdot \text{OPT})$).
- **Exact Closed-Form Pareto Frontier:** Proves that for any consistency level $\lambda \in [1, k]$, CDEB achieves worst-case robustness $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$.
- **Matching Adversarial Lower Bound:** Proves that no deterministic online caching algorithm can strictly improve upon this Pareto frontier.
- **Bounded Switching Regret:** Bounding additive overhead across $S$ non-stationary phase transitions to $\mathcal{O}(S \cdot k)$.
- **Sub-Logarithmic Degradation:** Proves expected competitive ratio of $\mathcal{O}(1 + \min(\bar{\eta}_S^* / \text{OPT}, \ln k))$ for randomized \textsc{RandCCME}.
- **Line-Rate Execution:** $\mathcal{O}(1)$ amortized time on cache hits and $\mathcal{O}(\log k)$ worst-case time on cache misses via indexed binary heaps.

---

## 2. Repository Architecture

```
.
├── CITATION.cff                      # Standard citation metadata
├── LICENSE                           # MIT Open-Source License
├── README.md                         # Project documentation and reproduction guide
├── .gitignore                        # Python and LaTeX build artifact exclusions
├── figures/                          # Publication-quality vector figures
│   ├── fig1_noise_tradeoff.png       # Figure 1: Noise vs. Competitive Ratio
│   ├── fig2_switching_tracking.png   # Figure 2: Non-Stationary Predictor Switching
│   └── fig3_latency_scaling.png      # Figure 3: Hardware Servicing Latency Scaling
├── paper/                            # Manuscript source and compiled PDF
│   ├── main.tex                      # Complete LaTeX manuscript with formal proofs
│   ├── references.bib                # Verified BibTeX database with active DOIs
│   ├── main.pdf                      # Compiled camera-ready PDF (592 KB)
│   └── README.md                     # LaTeX build instructions
├── research/                         # Research audit, evidence, and peer reviews
│   ├── candidate_selection.md        # 12 candidate screening with 100-pt rubric
│   ├── research_specification.md     # Formal definitions, theorems, and falsification criteria
│   ├── literature_review.md          # Comprehensive literature review and matrix
│   ├── novelty_assessment.md         # Originality analysis and rebuttals
│   ├── evidence_ledger.md            # Claim-by-claim verification ledger
│   ├── hostile_review_round_1.md     # Adversarial review round 1 (3 reviewer personas)
│   ├── hostile_review_round_2.md     # Adversarial review round 2 assessing revisions
│   ├── final_editorial_assessment.md # Final editorial decision simulation
│   ├── journal_selection.md          # OUP policy and $0 APC fee verification
│   ├── acceptance_assessment.md      # Acceptance risks and quality rubric
│   ├── limitations.md                # Theoretical boundaries and open problems
│   └── task_status.md                # Task tracking ledger
├── results/                          # Raw empirical metrics and summaries
│   ├── experiment_results.json       # In-process hardware timing and fault counts
│   └── benchmark_summary.md          # Formatted tables of all 4 experiments
├── src/                              # Clean, type-safe Python 3.14 caching engine
│   ├── __init__.py
│   └── caching_engine.py             # CDEB, RandCCME, Bélády, LRU, FIFO, Marker
├── submission/                       # Journal-specific submission package
│   ├── cover_letter.md               # Formal cover letter with author placeholders
│   ├── portal_walkthrough.md         # ScholarOne Manuscripts step-by-step guide
│   ├── author_input_register.md      # Categorized author inputs and declarations
│   ├── file_manifest.md              # Complete submission file manifest
│   └── final_approval_checklist.md   # Pre-submission decision gates
└── tests/                            # Automated pytest test suite
    └── test_caching.py               # 11 unit tests verifying theoretical invariants
```

---

## 3. Quick Start & Reproduction

### Prerequisites
- Python 3.10+ (tested on Python 3.14)
- Dependencies: `pytest`, `numpy`, `matplotlib`
- Optional (for LaTeX compilation): `tectonic` or `pdflatex`

### Installation
```bash
git clone <private-repo-url>
cd <repo-dir>
python -m pip install pytest numpy matplotlib
```

### Running Automated Test Suite
To verify all mathematical invariants, capacity bounds, and theoretical properties:
```bash
python -m pytest tests/test_caching.py -v
```
*Result: 11 passed in 0.12s (100% pass rate).*

### Running Empirical Benchmarks & Hardware Timings
To execute all 4 experimental benchmarks from first principles (preceded by 10 discarded warmup runs):
```bash
python experiments/run_experiments.py
```
*Outputs:* Raw metrics saved to `results/experiment_results.json` and figures to `figures/`.

### Compiling Manuscript PDF
```bash
tectonic paper/main.tex
```

---

## 4. Key Experimental Findings

1. **Noise Interpolation (Exp 1):** CDEB smoothly interpolates between $1$-consistency (competitive ratio $1.40$ on Zipfian distribution) and bounded worst-case performance ($1.64$), strictly outperforming LRU ($1.76$) and RobustLykouris across all noise regimes.
2. **Non-Stationary Switching (Exp 2):** On a multi-phase trace with $S=5$ sharp predictor shifts, dynamic CDEB achieves **879 faults**, representing a **$10.3\%$ fault reduction over the best static predictor** (980 faults) and a **$28.8\%$ fault reduction over LRU** (1235 faults).
3. **Servicing Latency (Exp 4):** Measured in-process using high-resolution performance counters (`QueryPerformanceCounter`), CDEB achieves servicing latencies well under $20\,\mu\text{s}$ per request, supporting throughputs exceeding $10^5$ requests/sec. At $k=500$, working set saturation drives latency down to $3.68\,\mu\text{s}$ ($271,469$ req/sec).

---

## 5. Citation

```bibtex
@article{pardeshi2026confidence,
  author    = {Rajveersinh Vishal Pardeshi},
  title     = {Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation},
  journal   = {The Computer Journal},
  year      = {2026},
  note      = {Submitted}
}
```

---

## 6. License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
