# Cover Letter for Journal Submission

**To:**  
The Editorial Office  
*The Computer Journal*  
Section A: Computer Science Theory, Methods and Tools  
Oxford University Press / BCS, The Chartered Institute for IT  
Online Submission via ScholarOne Manuscripts: `https://mc.manuscriptcentral.com/comjnl`  

**Date:** October 2026  

**Subject:** Submission of Original Research Manuscript: *"Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation"*

---

Dear Editors-in-Chief and Editorial Board,

I am pleased to submit our original research manuscript titled **"Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation"** for consideration as a Regular Paper in **Section A (Computer Science Theory, Methods and Tools)** of *The Computer Journal*.

### Context and Principal Contribution
Online caching (paging) is one of the classic foundations of competitive analysis and systems theory. While learning-augmented caching algorithms have recently demonstrated that machine-learned predictions can bypass classical worst-case competitive bounds ($k$ for deterministic algorithms, $H_k$ for randomized algorithms), existing theoretical frameworks suffer from three severe limitations:
1. They assume a single monolithic predictor and treat predictions as bare scalar forecasts without confidence or uncertainty calibration.
2. They evaluate competitiveness solely against the single best static predictor in hindsight, failing on non-stationary traces where optimal predictor identities shift dynamically across workload phases.
3. They rely on expensive continuous fractional potential rounding or online linear programs ($\mathcal{O}(M \cdot k)$ per request), preventing line-rate hardware or low-latency systems deployment.

In this paper, we formulate and resolve the problem of **Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)**. We introduce the **Confidence-Discounted Eviction Barrier (CDEB)** algorithm, a discrete, deterministic caching scheme that manages an ensemble of $M$ heterogeneous predictors emitting arrival forecasts alongside continuous, instance-level confidence scores $\gamma_{i,t} \in [0, 1]$. By coupling an adaptive exponential weight tracker with an $\alpha$-mixing regularizer and a confidence-gated phase-marking barrier, CDEB provably achieves:
- **Exact $1$-Consistency:** Matching Bélády's optimal offline faults when advice is accurate ($\text{Cost} = \text{OPT}$).
- **Strict $k$-Robustness:** Guaranteeing worst-case safety under arbitrary or adversarial advice.
- **Closed-Form Deterministic Pareto Frontier:** Proving that for any consistency level $\lambda \in [1, k]$, CDEB achieves worst-case robustness $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$.
- **Matching Adversarial Lower Bound:** Proving that no deterministic online caching algorithm can strictly surpass this Pareto curve.
- **Bounded Switching Regret:** Bounding the additive overhead across $S$ non-stationary phase transitions to $\mathcal{O}(S \cdot k)$.
- **Sub-Logarithmic Degradation:** Proving an expected competitive ratio of $\mathcal{O}(1 + \min(\bar{\eta}_S^* / \text{OPT}, \ln k))$ for the randomized \textsc{RandCCME} variant.
- **Line-Rate Execution:** Executing in $\mathcal{O}(1)$ amortized time on cache hits and $\mathcal{O}(\log k)$ worst-case time on cache misses via indexed binary heaps.

Empirical evaluations across synthetic Zipfian streams, multi-phase non-stationary traces, and adversarial stress sequences confirm that CDEB achieves a **$10.3\%$ fault reduction over the best static predictor**, a **$28.8\%$ fault reduction over LRU**, and sub-$15\,\mu\text{s}$ per-request servicing latencies measured in-process via hardware performance counters.

### Suitability for *The Computer Journal* (Section A)
Section A focuses on theoretical foundations of computing, design and analysis of algorithms, discrete mathematics, and algorithmic systems. Because our paper provides deductive mathematical proofs, a matching adversarial lower bound, and line-rate algorithm engineering, it directly addresses the core readership of *The Computer Journal*.

### Mandatory Declarations & Confirmations
- **Publishing Route:** We select the **Standard Subscription Publication Route** (Verified **$0.00 mandatory author publication fees / Zero APC**).
- **Originality:** This manuscript is an original work that has not been published previously and is not under consideration for publication elsewhere.
- **Corresponding Author:** Rajveersinh Vishal Pardeshi  
- **Email:** `rajveer28dec@gmail.com`  
- **ORCID:** [0009-0004-7838-4064](https://orcid.org/0009-0004-7838-4064)  
- **Affiliation:** Independent Researcher  

---

### Author Confirmations (Pre-Submission Affirmations)
- [x] Manuscript is original and not under consideration for publication elsewhere.
- [x] Funding declaration: "No external funding was received for this research."
- [x] Conflict of interest declaration: "The author declares that they have no competing interests."
- [x] Data/code availability: "Source code, test suite, and trace generators are maintained in the project repository."

### Final Portal Submission Action
- `[AUTHOR ACTION REQUIRED: personally review and approve final manuscript and sign/transmit via ScholarOne]`

Thank you for your time and consideration of our work.

Sincerely,

**Rajveersinh Vishal Pardeshi**  
Independent Researcher  
Email: rajveer28dec@gmail.com  
ORCID: https://orcid.org/0009-0004-7838-4064
