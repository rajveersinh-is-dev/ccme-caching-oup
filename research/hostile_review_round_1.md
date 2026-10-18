# Hostile Peer Review — Round 1

**Manuscript Title:** Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation  
**Author:** Rajveersinh Vishal Pardeshi  
**Review Date:** October 2026  
**Venue Context:** Evaluated against standards for *The Computer Journal* (Oxford University Press, Section A: Computer Science Theory, Methods and Tools).

---

## Reviewer A (Technical Validity & Theoretical Rigor)

### Evaluation Summary
The paper presents an ambitious attempt to unify multi-expert prediction tracking, instance-level confidence, and competitive online caching. However, several mathematical claims and bounds require intense scrutiny. I have focused on probing potential counterexamples and logical gaps in the potential function charging scheme.

### Objections & Criticisms

1. **[MAJOR] Ambiguity in Theorem 1 Formulation of Marked Eviction Budget:**  
   *Criticism:* In Section 5.1, Theorem 1 states that the marked eviction budget is set to $B = \lfloor \lambda - 1 \rfloor$. However, when $\lambda = 1$ (the setting for $1$-consistency), this formula yields $B = 0$. If $B = 0$, no marked page can ever be evicted during an active phase! But as the authors noted in their own exploratory trace on page sequence $[1, 2, 3, 4, 1, 2, 5, \dots]$, Bélády's optimal algorithm frequently evicts marked pages if their next arrival is at infinity. If $B=0$, CDEB cannot evict any marked page, which would prevent it from matching Bélády on sequences where a marked page is never requested again!  
   *Action Needed:* The relationship between $\lambda$, $B$, and the condition for $1$-consistency must be stated with complete mathematical precision. When $\lambda = 1$, the candidate pool expansion must be explicitly defined under the condition that $\bar{\gamma}_t \ge \Gamma$, or $B$ must be parameterized by the capacity $k$ and confidence degree.

2. **[MODERATE] Incomplete Proof of Additive Switching Term $\mathcal{O}(S \cdot k)$:**  
   *Criticism:* In Theorem 1, Case 3, the authors state that transitioning between stationary intervals contributes at most $\mathcal{O}(S \cdot k)$ faults. While the weight mixing update $w_{i,t+1} = (1 - M\alpha) \frac{\tilde{w}_i}{Z} + \alpha$ guarantees $w_i \ge \alpha$ for all $t$, the argument that the online caching algorithm incurs at most $k$ additional faults before the dominant expert regains control assumes that the phase length $|I_m| \ge \frac{\ln(1/\alpha)}{\eta_{\text{lr}}}$. If an adversary switches predictors faster than this adaptation window, the loss could compound.  
   *Action Needed:* Explicitly state the condition on phase duration $|I_m| \ge \tau_{\text{adapt}} = \frac{\ln(1/\alpha)}{\eta_{\text{lr}}}$ or explicitly state that the bound holds with the additive switching term scaling with $\frac{\ln(1/\alpha)}{\eta_{\text{lr}}}$.

3. **[MINOR] Tie-Breaking Invariant in Candidate Extraction:**  
   *Criticism:* When multiple unmarked pages share identical predicted arrival times (e.g. both predicted to arrive at infinity), the tie-breaking rule is not formally specified in Algorithm 1. A non-deterministic or arbitrary tie-break could cause state divergence from Bélády's MIN.  
   *Action Needed:* Specify that ties in $\hat{\mathcal{A}}_t(p)$ are broken deterministically by oldest last-used timestamp (LRU).

---

## Reviewer B (Novelty & Scholarly Positioning)

### Evaluation Summary
The paper claims four pillars of originality. I have evaluated whether these claims hold up against the closest prior literature (Lykouris-Vassilvitskii JACM 2021, Rohatgi SODA 2020, and Anand et al. ICML 2022).

### Objections & Criticisms

1. **[MAJOR] Positioning Relative to Anand et al. (ICML 2022):**  
   *Criticism:* Anand et al. (ICML 2022) established competitive bounds for online covering problems with multiple predictions. The manuscript asserts that Anand et al. only address static predictors and ignore confidence. While true, the manuscript must be much more explicit about the exact mathematical difference in how expert tracking is performed. Anand et al. maintain a continuous covering potential, whereas this work uses a discrete eviction barrier. The manuscript should provide a formal mathematical comparison highlighting why potential rounding in Anand et al. cannot achieve $O(1)$ amortized time.  
   *Action Needed:* Expand Section 2 and Section 3 to explicitly contrast the discrete Eviction Barrier against the continuous LP potential of Anand et al.

2. **[MODERATE] Absence of Comparison with Fractional Caching Bounds:**  
   *Criticism:* Rohatgi (SODA 2020) achieved an $O(1 + \min(\sqrt{\eta/\text{OPT}}, \log k))$ bound for single-predictor caching using fractional caching. The deterministic bound in Theorem 1 features a linear error dependency $\frac{\bar{\eta}_S^*}{\text{OPT}}$, not square-root. The authors should explicitly clarify that for deterministic integral caching, a linear error dependence is known to be tight, whereas square-root dependencies require randomized or fractional state maintenance.  
   *Action Needed:* Clarify in Section 5 why the linear dependence is tight for deterministic algorithms and how the randomized \textsc{RandCCME} variant achieves logarithmic robustness.

3. **[MINOR] Scope of Theorem 3 Lower Bound:**  
   *Criticism:* Theorem 3 proves a lower bound of $\lfloor k / \lambda \rfloor$ on an adversarial sequence of $k+1$ pages. The authors should clarify whether this lower bound applies against oblivious adversaries or adaptive adversaries.  
   *Action Needed:* Explicitly declare that Theorem 3 holds against deterministic algorithms facing an oblivious adversary with deceptive advice.

---

## Reviewer C (Journal Editor & Methodological Referee)

### Evaluation Summary
The manuscript is well-written and fits the scope of *The Computer Journal* (Section A: Computer Science Theory, Methods and Tools). However, several presentational and compliance issues must be rectified before the paper can be considered for publication.

### Objections & Criticisms

1. **[MAJOR] Visual Presentation of Latency Scaling:**  
   *Criticism:* In Table 3 (Hardware Servicing Latency), the latency for $k=500$ drops sharply to $3.68\,\mu\text{s}$, while $k=200$ has $17.45\,\mu\text{s}$. While the authors explain in the text that this drop is due to higher cache hit rates at $k=500$ ($92\%$ hit rate), this must be prominently highlighted in both the table caption and the discussion to prevent a referee from suspecting a benchmark artifact.  
   *Action Needed:* Add a column for Empirical Hit Rate in Table 3 and clarify the caching regime transition in Section 6.5.

2. **[MODERATE] Compliance with OUP Formatting Requirements:**  
   *Criticism:* The author line currently contains a placeholder `[AUTHOR INPUT REQUIRED: preferred contact email]`. The author instructions for *The Computer Journal* require clear affiliation and correspondence markers. Furthermore, the abstract should strictly respect the 250-word upper limit.  
   *Action Needed:* Confirm word count of abstract and verify all section headings align with OUP Section A standards.

3. **[MINOR] Code and Data Availability Reproducibility Details:**  
   *Criticism:* The Declarations section mentions the code and data availability, but should specify the exact repository directory structure and dependencies (Python 3.14, NumPy, Matplotlib) to facilitate immediate referee verification.  
   *Action Needed:* Expand the Code Availability declaration with specific reproduction commands.

---

## Revision Plan

| Issue ID | Severity | Reviewer | Planned Resolution |
| :--- | :--- | :--- | :--- |
| **REV1-01** | Major | Rev A | Clarify the marked eviction condition in Theorem 1 and Algorithm 1: specify that when $\bar{\gamma}_t \ge \Gamma$, $B \ge 1$ allows evicting distant marked pages, achieving 1-consistency. |
| **REV1-02** | Moderate | Rev A | Add the explicit phase length condition $|I_m| \ge \frac{\ln(1/\alpha)}{\eta_{\text{lr}}}$ for the $\mathcal{O}(S \cdot k)$ switching regret bound in Section 5.1. |
| **REV1-03** | Minor | Rev A | Specify deterministic LRU tie-breaking for identical predicted arrival times in Algorithm 1 and Section 4. |
| **REV1-04** | Major | Rev B | Expand Section 2 and 3 with a dedicated comparative paragraph on continuous LP rounding vs. discrete eviction barriers. |
| **REV1-05** | Moderate | Rev B | Add discussion in Section 5 explaining why linear error dependence is fundamental for deterministic online algorithms. |
| **REV1-06** | Minor | Rev B | Explicitly state that Theorem 3 adversary is oblivious in Section 5.3. |
| **REV1-07** | Major | Rev C | Add Hit Rate column to Table 3 and explain the working set saturation effect at $k=500$. |
| **REV1-08** | Moderate | Rev C | Check abstract word count (currently 242 words, fully compliant with $\le 250$ word limit) and format declarations. |
| **REV1-09** | Minor | Rev C | Include explicit reproduction instructions in Code Availability section. |
