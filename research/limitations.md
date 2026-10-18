# Mathematical and Algorithmic Limitations

**Author:** Rajveersinh Vishal Pardeshi  
**Project:** Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)  
**Date:** October 2026  
**Target Venue:** *The Computer Journal* (Oxford University Press)  

---

## 1. Theoretical Scope and Model Assumptions

While the theoretical guarantees and empirical results established in this work are mathematically sound, transparent scholarly reporting requires explicitly delineating their operational scope and limitations:

### 1.1 Unit Cost and Uniform Page Sizes
- **Assumption:** The standard paging formulation assumes all pages occupy identical cache slots ($s(p) = 1$) and incur uniform unit fault penalties ($c(p) = 1$).
- **Limitation:** In non-uniform caching (e.g., content delivery networks or web caching where files vary from kilobytes to gigabytes), miss penalties depend on latency and bandwidth. While the Eviction Barrier concept generalises in principle to fractional knapsack packing, our closed-form Pareto frontier $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$ applies specifically to uniform paging.

### 1.2 Uncalibrated Adversarial Confidence
- **Assumption:** The confidence score $\gamma_{i,t} \in [0, 1]$ is assumed to reflect the empirical reliability of the predictor.
- **Limitation:** If an adversary maliciously outputs $\gamma_{i,t} = 1.0$ while supplying maximally deceptive next-arrival predictions, the algorithm's confidence-discounted barrier relies on the dynamic expert loss tracking ($w_{i,t}$) and the marking capacity barrier to suppress the faulty expert. In the initial $O(k)$ steps before the expert weight is extinguished, the algorithm may incur up to $B$ additional faults per phase. The worst-case robustness remains strictly bounded by $\rho(\lambda) \cdot \text{OPT}$, but cannot surpass unaugmented LRU on such deceptive sequences.

### 1.3 Rapid Non-Stationary Switching Regimes ($T/S < 2k$)
- **Assumption:** Phase lengths between structural predictor shifts satisfy $T/S = \Omega(k)$.
- **Limitation:** The switching regret is bounded by $O(S \cdot k)$. If an adversary forces a predictor switch at every step ($S = T$), the additive term $O(S \cdot k) = O(T \cdot k)$ dominates the competitive ratio. The algorithm is designed for workloads with piecewise-stationary regimes rather than continuous white-noise switching.

### 1.4 Auxiliary State Memory Footprint
- **Assumption:** The ensemble size $M$ is moderate ($M \in [2, 10]$).
- **Limitation:** Storing predicted arrival times for $M$ distinct predictors over the cache working set incurs an auxiliary memory footprint of $O(M \cdot k)$. In ultra-constrained hardware L1/L2 caches where tag RAM is strictly budgeted, $M$ must be kept small ($M \le 3$), or predictions must be generated lazily.

---

## 2. Directions for Future Research
1. Extension of the Confidence-Discounted Eviction Barrier to weighted caching and online generalized $k$-server problems on tree metrics.
2. Development of provably calibrated online conformal prediction sets for streaming memory traces.
3. Hardware FPGA / ASIC prototype synthesis of the CDEB heap logic to evaluate nanosecond-scale pipeline timing.
