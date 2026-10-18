# Formal Research Specification

**Project:** Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching)  
**Author:** Rajveersinh Vishal Pardeshi  
**Date:** October 2026  
**Target Journal:** *The Computer Journal* (Oxford University Press, Section A: Computer Science Theory, Methods and Tools)  

---

## 1. Problem Formulation & Exact Mathematical Definitions

### 1.1 The Caching (Paging) Problem
Let $\mathcal{U} = \{1, 2, \dots, N\}$ denote a discrete universe of $N$ distinct memory pages.  
A cache $\mathcal{C}$ of integer capacity $k \ge 2$ ($k < N$) is maintained across a discrete time horizon $t \in \{1, 2, \dots, T\}$.  
At each discrete time step $t$, an online request $r_t \in \mathcal{U}$ is issued from an input sequence $\sigma = (r_1, r_2, \dots, r_T)$.

- **State Transition:** Let $\mathcal{C}_{t-1} \subset \mathcal{U}$ denote the set of pages present in the cache immediately prior to step $t$ ($|\mathcal{C}_{t-1}| \le k$).
- **Cache Hit:** If $r_t \in \mathcal{C}_{t-1}$, the request is served with zero operational cost: $\mathcal{C}_t = \mathcal{C}_{t-1}$, $\text{cost}_t = 0$.
- **Cache Miss (Fault):** If $r_t \notin \mathcal{C}_{t-1}$, a page fault occurs ($\text{cost}_t = 1$). If $|\mathcal{C}_{t-1}| = k$, the algorithm must select an eviction victim $e_t \in \mathcal{C}_{t-1}$ to be replaced:
  $$\mathcal{C}_t = (\mathcal{C}_{t-1} \setminus \{e_t\}) \cup \{r_t\}.$$
- **Total Operational Cost:**
  $$\text{Cost}_{\text{ALG}}(\sigma) = \sum_{t=1}^T \mathbf{1}_{\{ r_t \notin \mathcal{C}_{t-1} \}}.$$
- **Offline Benchmark:** $\text{OPT}(\sigma)$ denotes the minimum number of page faults incurred by an optimal clairvoyant offline algorithm (Bélády's MIN algorithm, which at each fault evicts the page whose next request occurs furthest in the future).

### 1.2 Multi-Expert Ensemble with Calibrated Confidence
Rather than assuming a single static predictor, the algorithm is coupled to an ensemble of $M \ge 2$ distinct predictors (experts) $\mathcal{P} = \{P_1, P_2, \dots, P_M\}$.
At time $t$, each predictor $i \in [M]$ emits:
1. **Next Arrival Prediction:** For each page $p \in \mathcal{C}_{t-1} \cup \{r_t\}$, an estimated next request arrival index:
   $$\hat{\tau}_{i,t}(p) \in \{t+1, t+2, \dots, T, \infty\}.$$
2. **Instance Confidence Score:** A scalar confidence degree:
   $$\gamma_{i,t} \in [0, 1].$$
   where $\gamma_{i,t} = 1$ denotes complete predictive certainty, and $\gamma_{i,t} = 0$ denotes uncalibrated noise.

### 1.3 True Ground Truth and Error Metrics
Let $\tau_t(p)$ denote the true next arrival time of page $p$ after time step $t$:
$$\tau_t(p) = \begin{cases} \min \{ s \in \{t+1, \dots, T\} : r_s = p \} & \text{if } \exists s > t \text{ s.t. } r_s = p, \\ \infty & \text{otherwise.} \end{cases}$$

- **Pointwise Arrival Error:** For a page $p$, the error of predictor $i$ at step $t$ is:
  $$\delta_{i,t}(p) = |\min(\hat{\tau}_{i,t}(p), T+1) - \min(\tau_t(p), T+1)|.$$
- **Confidence-Discounted Cumulative Error:** The effective error incurred by predictor $i$ over sequence $\sigma$ is:
  $$\eta_i(\sigma) = \sum_{t=1}^T \left( \gamma_{i,t} \cdot \frac{\delta_{i,t}(r_t)}{k} + (1 - \gamma_{i,t}) \cdot 1 \right).$$

### 1.4 Dynamic Switching Ground Truth ($S$-Switches)
A sequence of requests often exhibits phase transitions where predictor $P_1$ excels in phase 1 (e.g. recency-dominated), while $P_2$ excels in phase 2 (frequency-dominated).
Let $\Pi_S$ denote the set of all partitions of $\{1, \dots, T\}$ into $S+1$ contiguous intervals $\mathcal{I} = (I_1, I_2, \dots, I_{S+1})$, with an assigned predictor index sequence $(j_1, j_2, \dots, j_{S+1}) \in [M]^{S+1}$.
The **$S$-switch dynamic optimal prediction error** is defined as:
$$\eta_S^*(\sigma) = \min_{\mathcal{I} \in \Pi_S, (j_1, \dots, j_{S+1})} \sum_{m=1}^{S+1} \sum_{t \in I_m} \left( \gamma_{j_m,t} \cdot \frac{\delta_{j_m,t}(r_t)}{k} + (1 - \gamma_{j_m,t}) \right).$$

---

## 2. Core Algorithmic Architecture: Confidence-Discounted Eviction Barrier (CDEB)

### 2.1 Online Expert Weight Tracking with Switching Regularization
CDEB tracks predictor performance online via discounted exponential weights with an $\alpha$-mixing floor to adapt to non-stationary switches.
For each predictor $i \in [M]$:
- Initialize $w_{i,1} = \frac{1}{M}$.
- At step $t$, compute instantaneous loss:
  $$\ell_{i,t} = \gamma_{i,t} \cdot \mathbf{1}_{\{ \hat{\tau}_{i,t}(r_t) \neq \tau_t(r_t) \}} + (1 - \gamma_{i,t}) \cdot \frac{1}{2}.$$
- Update unnormalized weight:
  $$\tilde{w}_{i,t+1} = w_{i,t} \cdot \exp(-\eta_{\text{lr}} \cdot \ell_{i,t}).$$
- Apply switching regularizer with mixing parameter $\alpha \in (0, 1/M)$:
  $$w_{i,t+1} = (1 - M\alpha) \frac{\tilde{w}_{i,t+1}}{\sum_{j=1}^M \tilde{w}_{j,t+1}} + \alpha.$$

### 2.2 Confidence-Discounted Next Arrival Score
For each page $p \in \mathcal{C}_{t-1}$, CDEB computes a composite predicted arrival score:
$$\hat{\mathcal{A}}_t(p) = \sum_{i=1}^M w_{i,t} \left[ \gamma_{i,t} \cdot \hat{\tau}_{i,t}(p) + (1 - \gamma_{i,t}) \cdot \tau_{\text{LRU}}(p) \right]$$
where $\tau_{\text{LRU}}(p) = t - \text{last\_access}(p)$ projects the conservative fallback policy (Least Recently Used).

### 2.3 The Eviction Barrier Invariant
To ensure strict worst-case robustness regardless of adversarial advice, CDEB maintains a **Marking Barrier**:
- Time is partitioned into phases. A phase ends when $k$ distinct pages have been requested since the start of the phase.
- Within a phase, each requested page is marked.
- **Barrier Condition:** Marked pages are protected from eviction.
- Eviction candidates are strictly restricted to the set of **unmarked pages**:
  $$e_t = \arg\max_{p \in \mathcal{C}_{t-1} \setminus \mathcal{M}_t} \hat{\mathcal{A}}_t(p).$$
- If all pages in $\mathcal{C}_{t-1}$ are marked, a phase reset occurs: all marks are cleared except for $r_t$, which remains marked.

---

## 3. Formal Theoretical Objectives (Theorems to Prove)

### Theorem 1 (Deterministic Consistency-Robustness Frontier)
Let $\lambda \in [1, k]$ be a user-selected consistency parameter. The deterministic CDEB algorithm achieves:
$$\text{Cost}_{\text{CDEB}}(\sigma) \le \lambda \cdot \text{OPT}(\sigma) + \min\left( \frac{\eta_S^*(\sigma)}{\text{OPT}(\sigma)}, \rho(\lambda) \right) \cdot \text{OPT}(\sigma) + O(S \cdot k)$$
where $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$ is the worst-case robustness bound.  
Specifically:
- If predictions are perfect ($\eta_S^* = 0, \gamma = 1, S = 0$), $\text{Cost}_{\text{CDEB}}(\sigma) = \text{OPT}(\sigma)$ (1-consistency).
- If predictions are adversarial ($\eta_S^* \to \infty$), $\text{Cost}_{\text{CDEB}}(\sigma) \le k \cdot \text{OPT}(\sigma)$ ($k$-robustness).

### Theorem 2 (Randomized CC-ME Marking Guarantee)
Under randomized phase eviction where the unmarked page $p$ is evicted with probability proportional to $\exp(\theta \cdot \hat{\mathcal{A}}_t(p))$, the expected cost satisfies:
$$\mathbb{E}[\text{Cost}_{\text{Rand-CCME}}(\sigma)] \le \left( 1 + O\left( \min\left( \frac{\eta_S^*(\sigma)}{\text{OPT}(\sigma)}, \ln k \right) \right) \right) \text{OPT}(\sigma) + O(S \cdot k).$$

### Theorem 3 (Matching Adversarial Lower Bound / Pareto Optimality)
For any deterministic online caching algorithm $\mathcal{A}$ that achieves consistency $\lambda \in [1, k)$ on sequences with perfect predictions, there exists an adversarial request sequence $\sigma_{\text{adv}}$ equipped with uninformative or misleading predictions on which:
$$\frac{\text{Cost}_{\mathcal{A}}(\sigma_{\text{adv}})}{\text{OPT}(\sigma_{\text{adv}})} \ge \left\lfloor \frac{k}{\lambda} \right\rfloor.$$
Thus, no deterministic online caching algorithm can strictly improve upon the CDEB consistency-robustness frontier.

### Theorem 4 (Per-Request Computational Complexity)
By maintaining unmarked pages in an indexed binary max-heap keyed by $\hat{\mathcal{A}}_t(p)$ alongside a hash map for $O(1)$ lookups, CDEB executes page hit updates in $O(1)$ amortized time and page miss evictions in $O(\log k)$ worst-case time.

---

## 4. Empirical Success & Falsification Criteria

### 4.1 Falsification Tests
The claims shall be considered **falsified** if any of the following occur:
1. **Robustness Violation:** Any request sequence produces $\text{Cost}_{\text{CDEB}}(\sigma) > k \cdot \text{OPT}(\sigma)$ in deterministic mode.
2. **Consistency Violation:** On any trace where all predictors are perfect ($\eta_S^* = 0, \gamma = 1$), $\text{Cost}_{\text{CDEB}}(\sigma) > \text{OPT}(\sigma)$.
3. **Switching Regret Explosion:** When switching frequency is bounded ($T/S \ge 2k$), the empirical competitive ratio degrades superlinearly with $S$.
4. **Computational Blowup:** Average per-request servicing time exceeds $O(\log k)$ empirically or scales with $N$ rather than $k$.

### 4.2 Minimum Conditions for Final Acceptance
- Formal mathematical proof of Theorems 1, 2, 3, and 4 with zero logical gaps.
- 100% pass rate across the automated test suite (`pytest`) testing all boundary conditions ($k=2$, $N \gg k$, extreme non-stationarity, all-zero confidence, all-one confidence, adversarial advice).
- Zero hardcoded lookup tables, zero precalculated constants, real microsecond hardware performance measurements (`time.perf_counter_ns`) with 5+ warmups.
