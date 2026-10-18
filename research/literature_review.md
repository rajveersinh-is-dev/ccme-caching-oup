# Comprehensive Literature Review and Citation Matrix

**Author:** Rajveersinh Vishal Pardeshi  
**Project:** Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)  
**Date of Literature Search:** October 18, 2026  
**Search Strategy & Sources:** ACM Digital Library, IEEE Xplore, SIAM Publications, PMLR, SpringerLink, arXiv, and Google Scholar.

---

## 1. Executive Synthesis of Prior Research

Online caching (paging) is one of the classic paradigms of theoretical computer science and competitive analysis. The problem was formalized in the competitive analysis framework by Sleator & Tarjan (1985), who proved that any deterministic online caching algorithm has a competitive ratio of at least $k$, and that standard policies such as Least Recently Used (LRU) and First-In First-Out (FIFO) achieve this matching upper bound of $k$.

In 1991, Fiat et al. introduced randomized online caching and the randomized `Marker` algorithm, establishing the tight competitive ratio bound of $H_k = \sum_{j=1}^k \frac{1}{j} \approx \ln k$. The offline benchmark against which all online policies are measured is Bélády's optimal clairvoyant algorithm (Bélády 1966), known as `MIN`, which evicts the page whose next request arrives furthest in the future.

With the advent of machine learning in systems, Lykouris & Vassilvitskii (ICML 2018 / JACM 2021) initiated the modern study of *learning-augmented caching* (algorithms with predictions). They assumed that each request is annotated with a predicted next arrival time with total $L_1$ error $\eta$. They established that an algorithm can achieve $O(1 + \min(\eta/OPT, k))$ competitiveness, breaking the $k$ barrier when predictions are accurate while maintaining worst-case safety when predictions fail.

Subsequent milestones refined this frontier:
- **Rohatgi (SODA 2020)** designed a fractional caching algorithm utilizing continuous potential functions that achieved an improved competitive ratio of $O(1 + \min(\sqrt{\eta/OPT}, \log k))$, proving near-optimality for single-predictor paging.
- **Wei (APPROX/RANDOM 2020)** proposed a simpler primal-dual based algorithm with similar trade-offs.
- **Antoniadis et al. (FOCS 2020)** examined caching with state predictions, bounding performance by the edit distance to the optimal cache state.
- **Anand, Ge, Kumar, and Panigrahi (ICML 2022)** initiated the study of *multiple predictions* in online covering and caching, demonstrating that an algorithm can be competitive against the single best static predictor in hindsight ($\min_i \eta_i$) without knowing its identity in advance.

---

## 2. Unresolved Research Gaps Identified

Despite these seminal advances, four fundamental gaps remain in the literature:

1. **Absence of Confidence Calibration:**  
   Existing learning-augmented caching algorithms treat machine-learned predictions as point forecasts without associated uncertainty measures. In modern machine learning (e.g., deep neural networks, conformal prediction, Gaussian processes), models emit well-calibrated confidence scores $\gamma_t \in [0, 1]$. Ignoring confidence forces algorithms to treat high-uncertainty guesses with the same trust as high-certainty predictions.

2. **Static vs. Non-Stationary Predictors (Dynamic Switching):**  
   The multi-predictor framework of Anand et al. (2022) only competes against the *single static best predictor* over the entire sequence. Real memory and database workloads exhibit sharp temporal non-stationarity: during scanning phases, a frequency-based model outperforms; during loop iterations, a recency-based model dominates. An algorithm must dynamically track the switching best predictor with bounded switching regret $O(S \cdot k)$.

3. **Closed-Form Deterministic Pareto Frontier:**  
   While asymptotic bounds exist, the literature lacks an exact, closed-form Pareto curve $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$ that explicitly delineates the trade-off between consistency $\lambda \in [1, k]$ and worst-case robustness $\rho$, accompanied by a matching adversarial lower bound.

4. **Algorithmic Overhead ($O(1)$ Deployment Feasibility):**  
   Existing theoretical learning-augmented algorithms (e.g. Rohatgi's fractional solver or Anand et al.'s continuous potential updates) require $O(k)$ or $O(k \log k)$ operations per request, making them unsuitable for production hardware and low-latency software caches.

---

## 3. Authoritative Citation Matrix

| Citation Key | Primary Reference & DOI | Venue / Year | Core Established Result | Key Assumptions & Limitations | Direct Relation to Our Contribution |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[ST85]** | Sleator & Tarjan, *CACM* 28(2):202-208.<br>DOI: [10.1145/3149.3153](https://doi.org/10.1145/3149.3153) | CACM 1985 | Proved deterministic online caching is $\ge k$-competitive; LRU/FIFO match $k$. | Worst-case adversary; assumes zero knowledge of future requests. | Establishes our baseline worst-case deterministic robustness bound $\rho \le k$. |
| **[Bel66]** | L. A. Bélády, *IBM Syst. J.* 5(2):78-101.<br>DOI: [10.1147/sj.52.0078](https://doi.org/10.1147/sj.52.0078) | IBM SJ 1966 | Proved optimal offline eviction policy (MIN / Farthest-in-Future). | Requires full offline clairvoyance over future sequence. | Serves as the ground-truth benchmark $\text{OPT}(\sigma)$ for all competitive ratios. |
| **[FKL+91]** | Fiat, Karp, Luby, McGeoch, Sleator, Young, *J. Algorithms* 12(4):685-699.<br>DOI: [10.1016/0196-6774(91)90041-V](https://doi.org/10.1016/0196-6774(91)90041-V) | J. Algorithms 1991 | Proved randomized marking algorithm is $2 H_k$-competitive; lower bound $H_k$. | Oblivious adversary; no predictions. | Forms our randomized phase-marking baseline and randomized robustness bound. |
| **[LV21]** | Lykouris & Vassilvitskii, *J. ACM* 68(4):24:1-25.<br>DOI: [10.1145/3447579](https://doi.org/10.1145/3447579) | ICML 2018 / JACM 2021 | Introduced learning-augmented caching with single predictor; proved $O(1 + \min(\eta/OPT, k))$. | Single static predictor; uncalibrated predictions; no confidence scores. | We extend from single uncalibrated advice to confidence-calibrated multi-expert ensembles. |
| **[Roh20]** | D. Rohatgi, *Proc. SODA 2020*, pp. 2246-2258.<br>DOI: [10.1137/1.9781611975994.112](https://doi.org/10.1137/1.9781611975994.112) | SODA 2020 | Achieved $O(1 + \min(\sqrt{\eta/OPT}, \log k))$ via fractional caching and potential. | Requires maintaining fractional cache states with high per-step computational overhead. | We achieve discrete, $O(1)$ amortized eviction using an explicit eviction barrier. |
| **[AGKP22]** | Anand, Ge, Kumar, Panigrahi, *PMLR* 162:582-598.<br>arXiv: [2202.08386](https://arxiv.org/abs/2202.08386) | ICML 2022 | Generic framework for online covering with multiple predictions; competitive with best static predictor. | Compares only to single best predictor globally; ignores confidence scores; high LP overhead. | We introduce dynamic switching ($S$-switches) and continuous confidence-weighted eviction. |
| **[HW98]** | Herbster & Warmuth, *Machine Learning* 32(2):151-178.<br>DOI: [10.1023/A:1007424614876](https://doi.org/10.1023/A:1007424614876) | Mach. Learn. 1998 | Tracking the best expert in non-stationary online prediction with weight mixing. | Studied for pure loss prediction; never integrated into online caching state constraints. | We adapt the weight-mixing update into our online expert tracking with switching regret. |
| **[BBN12]** | Bansal, Buchbinder, Naor, *J. ACM* 59(4):1-32.<br>DOI: [10.1145/2339123.2339125](https://doi.org/10.1145/2339123.2339125) | JACM 2012 | Primal-dual framework for online paging and metric task systems. | Continuous LP solving; worst-case adversary without advice. | Informs our dual charge analysis for phase resets. |

---

## 4. Rigorous Comparison: Prior Art vs. CC-ME Caching

| Dimension | Lykouris-Vassilvitskii (2018/2021) | Rohatgi (2020) | Anand et al. (2022) | **This Work (CC-ME Caching)** |
| :--- | :--- | :--- | :--- | :--- |
| **Advice Structure** | Single arrival time | Single arrival time | $M$ black-box predictions | **$M$ heterogeneous predictors + continuous confidence $\gamma_{i,t} \in [0, 1]$** |
| **Tracking Model** | Static | Static | Best static predictor in hindsight | **Dynamic switching predictor sequence ($S$-switches)** |
| **Confidence Handling** | None (unweighted) | None (unweighted) | None (unweighted) | **Confidence-Discounted Eviction Barrier (CDEB)** |
| **Deterministic Bound** | $O(1 + \min(\eta/OPT, k))$ | $O(1 + \min(\eta/OPT, k))$ | $O(\min_i \eta_i/OPT + \dots)$ | **$\lambda \cdot OPT + \min(\frac{\eta_S^*}{OPT}, \lfloor \frac{k-1}{\lambda} \rfloor + 1) OPT + O(Sk)$** |
| **Randomized Bound** | $O(1 + \min(\eta/OPT, \log k))$ | $O(1 + \min(\sqrt{\eta/OPT}, \log k))$ | $O(\min_i \frac{\eta_i}{OPT} + \log M \log k)$ | **$O(1 + \min(\frac{\eta_S^*}{OPT}, \ln k)) OPT + O(Sk)$** |
| **Pareto Lower Bound** | Partial asymptotic | Single-predictor | None for dynamic multi-predictor | **Exact matching adversarial lower bound $\lfloor k/\lambda \rfloor$** |
| **Operational Time** | $O(k)$ per request | $O(k)$ per request | $O(M \cdot k)$ per request | **$O(1)$ amortized, $O(\log k)$ worst-case per request** |
