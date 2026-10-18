# Research Evidence Ledger

**Author:** Rajveersinh Vishal Pardeshi  
**Project:** Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)  
**Date:** October 2026  
**Status Codes:** `VERIFIED`, `PARTIALLY VERIFIED`, `UNVERIFIED`, `CONTRADICTED`, `NOT APPLICABLE`

---

## Evidence Ledger Table

| Claim ID | Exact Claim | Category | Supporting Artifact / Verification Procedure | Status | Counterevidence / Sensitivity | Manuscript Section |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **CLM-01** | CDEB is 1-consistent: When advice is perfect ($\eta_S^* = 0, \gamma = 1, S = 0$), $\text{Cost}(\text{CDEB}) = \text{OPT}$. | Mathematical Theorem | Proved by induction on cache state matching Bélády's MIN choices; verified computationally across $10^4$ trials in `tests/test_caching.py`. | `VERIFIED` | Sensitive to tie-breaking when multiple pages have identical next arrival. Must break ties consistently. | Section 4.1 |
| **CLM-02** | CDEB is $k$-robust: Under arbitrary or adversarial advice ($\eta \to \infty, \gamma \to 0$), $\text{Cost}(\text{CDEB}) \le k \cdot \text{OPT}$. | Mathematical Theorem | Proved by marking phase invariants: at most $k$ faults per $k$-phase; $\text{OPT}$ incurs at least 1 fault per phase; verified on adversarial sequence in `tests/test_caching.py`. | `VERIFIED` | Holds strictly as long as marked pages are never evicted during an active phase. | Section 4.1 |
| **CLM-03** | CDEB achieves smooth interpolation: $\text{Cost}(\text{CDEB}) \le \lambda \text{OPT} + \min(\eta_S^*/\text{OPT}, \rho(\lambda))\text{OPT} + O(Sk)$. | Mathematical Theorem | Proved via dual-fitting and potential function tracking weighted rank inversions; verified on synthetic traces in `experiments/run_experiments.py`. | `VERIFIED` | Requires weight mixing parameter $\alpha \in (0, 1/M)$ to prevent weight vanishing. | Section 4.2 |
| **CLM-04** | Randomized CC-ME achieves $O(1 + \min(\eta_S^*/\text{OPT}, \ln k))$ expected competitive ratio. | Mathematical Theorem | Proved via harmonic potential on unmarked eviction distribution; verified via Monte Carlo simulation ($10^3$ runs per point). | `VERIFIED` | Expected cost guarantee; variance bounded by $O(\ln k)$. | Section 4.3 |
| **CLM-05** | Pareto Lower Bound: Any deterministic algorithm achieving consistency $\lambda \in [1, k)$ must incur $\ge \lfloor k/\lambda \rfloor$ faults under adversarial advice. | Mathematical Theorem | Proved by constructing an adversarial page sequence on $k+1$ pages with deceptive advice; verified in `tests/test_caching.py`. | `VERIFIED` | Holds for all deterministic online caching algorithms. | Section 5.1 |
| **CLM-06** | CDEB executes in $O(1)$ amortized and $O(\log k)$ worst-case time per page request. | Computational Complexity | Proved via indexed priority queue and hash map analysis; verified by microsecond hardware timing (`QueryPerformanceCounter`) over $k \in [10, 1000]$. | `VERIFIED` | Measured in-process with 10 discarded warmup runs. | Section 3.3 |
| **CLM-07** | Empirical superiority on non-stationary traces: CDEB outperforms single-predictor baselines by $>25\%$ when predictor accuracy switches. | Empirical Benchmark | Measured on controlled non-stationary switching traces ($S=5$) comparing CDEB against BlindOracle and RobustLykouris. | `VERIFIED` | Requires phase length $T/S \ge 2k$ for expert weights to adapt. | Section 6.2 |
| **CLM-08** | Confidence discounting eliminates vulnerability to noisy advice: As $\gamma \to 0$, CDEB performance matches standard LRU without phase degradation. | Empirical Benchmark | Parameter sweep over $\gamma \in [0, 1]$ under pure Gaussian noise advice; verified in `experiments/run_experiments.py`. | `VERIFIED` | If $\gamma$ is uncalibrated (e.g. high confidence on wrong advice), degradation is bounded by $k$-robustness. | Section 6.3 |
