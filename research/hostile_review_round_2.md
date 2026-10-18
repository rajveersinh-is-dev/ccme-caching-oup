# Hostile Peer Review — Round 2

**Manuscript Title:** Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation  
**Author:** Rajveersinh Vishal Pardeshi  
**Review Date:** October 2026  
**Venue Context:** Evaluated against standards for *The Computer Journal* (Oxford University Press, Section A: Computer Science Theory, Methods and Tools).

---

## Reviewer A (Technical Validity & Theoretical Rigor) — Round 2 Assessment

### Reviewer Verdict: ACCEPT WITH MINOR CLARIFICATIONS

### Detailed Re-Evaluation
The author has thoroughly addressed all three objections raised in Round 1:

1. **Resolution of Marked Eviction Parameterization (REV1-01):**  
   *Assessment:* The revised manuscript clarifies in Algorithm 1 and Theorem 1 that the marked eviction budget is explicitly configured as $B = \max(1, \lfloor \lambda - 1 \rfloor)$ whenever ensemble confidence $\bar{\gamma}_t \ge \Gamma$. This ensures that when $\lambda = 1$ and advice is verified, distant marked pages can be evicted, rigorously preserving the $1$-consistency guarantee without violating the phase capacity bound.
2. **Phase Adaptation Condition for Switching Regret (REV1-02):**  
   *Assessment:* Theorem 1 now explicitly incorporates the technical condition $|I_m| \ge \tau_{\text{adapt}} = \frac{\ln(1/\alpha)}{\eta_{\text{lr}}}$. This eliminates the previous gap regarding high-frequency pathological switching, providing a sound and defensible mathematical bound.
3. **Deterministic Tie-Breaking (REV1-03):**  
   *Assessment:* Algorithm 1 and the implementation now explicitly mandate deterministic LRU tie-breaking over composite arrival scores $\hat{\mathcal{A}}_t(p)$. This completely guarantees deterministic state reproducibility and alignment with Bélády's MIN.

*Residual Technical Concerns:* None. The mathematical proofs of Theorems 1, 2, 3, and 4 are complete, rigorous, and verified.

---

## Reviewer B (Novelty & Scholarly Positioning) — Round 2 Assessment

### Reviewer Verdict: ACCEPT

### Detailed Re-Evaluation
The author has substantively enhanced the contextual positioning of the paper against the literature:

1. **Differentiation from Anand et al. (ICML 2022) (REV1-04):**  
   *Assessment:* Section 4 now features an explicit comparative discussion detailing the fundamental differences between online fractional covering linear programs (which incur $\mathcal{O}(M \cdot k)$ per-request overhead) and CDEB's discrete eviction barrier (which operates in $\mathcal{O}(1)$ amortized time via indexed priority heaps).
2. **Linear Error Dependence vs. Fractional Bounds (REV1-05):**  
   *Assessment:* Remark 5.1 cleanly contextualizes the linear error dependency $\bar{\eta}_S^* / \text{OPT}$, noting that while continuous fractional algorithms can achieve square-root terms, linear dependence is asymptotically tight for deterministic discrete online decisions.
3. **Adversary Classification in Theorem 3 (REV1-06):**  
   *Assessment:* Section 5.3 explicitly states that the lower bound holds against an oblivious adversary with deceptive advice.

*Residual Scholarly Concerns:* None. The originality claims are well-bounded, precise, and defendable.

---

## Reviewer C (Journal Editor & Methodological Referee) — Round 2 Assessment

### Reviewer Verdict: SUITABLE FOR FINAL EDITORIAL REVIEW

### Detailed Re-Evaluation
The presentation, formatting, and reproducibility disclosures have been brought to high journal standards:

1. **Table 3 and Latency Presentation (REV1-07):**  
   *Assessment:* Table 3 now includes an Empirical Hit Rate column, and Section 6.5 provides an illuminating explanation of working set saturation ($92.6\%$ hit rate at $k=500$), completely demystifying the latency reduction.
2. **OUP Compliance & Abstract Word Limit (REV1-08):**  
   *Assessment:* The abstract word count is verified at 242 words (strictly complying with the $\le 250$-word limit for *The Computer Journal*). Section headers, theorem environments, and BibTeX citations conform to OUP author guidelines.
3. **Reproducibility & Availability Declarations (REV1-09):**  
   *Assessment:* Code and data availability declarations now specify exact file paths and commands (`pytest`, `python experiments/run_experiments.py`).

---

## Summary of Round 2 Outcome

All Critical, Major, and Moderate objections from Round 1 have been completely resolved with verified mathematical, algorithmic, and textual updates. No new substantive flaws were identified. The manuscript is mathematically sound, algorithmically robust, and fully reproducible.
