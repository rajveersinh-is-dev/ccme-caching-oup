# Exhaustive Submission-Portal Walkthrough: ScholarOne Manuscripts

**Target Journal:** *The Computer Journal* (Oxford University Press / BCS)  
**Portal URL:** [https://mc.manuscriptcentral.com/comjnl](https://mc.manuscriptcentral.com/comjnl)  
**Manuscript Title:** Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation  
**Author:** Rajveersinh Vishal Pardeshi  

---

## Overview of ScholarOne Manuscripts Workflow

The submission process on ScholarOne Manuscripts consists of 7 structured steps. Below is the field-by-field walkthrough, containing the prepared data and explicit placeholders where personal author action is required.

---

### Step 1: Type, Title, and Abstract

| Step | Field Label | Requirement | What the Field Means | Prepared Value / Required Author Input |
| :---: | :--- | :---: | :--- | :--- |
| 1.1 | **Manuscript Type** | Mandatory | The publication category of the submission. | Select: `Original Article` (or `Regular Paper`). |
| 1.2 | **Target Section** | Mandatory | The specific section within *The Computer Journal*. | Select: `Section A: Computer Science Theory, Methods and Tools`. |
| 1.3 | **Title** | Mandatory | Full manuscript title. | `Confidence-Calibrated Multi-Expert Online Caching: Dynamic Predictor Tracking, Tight Consistency-Robustness Frontiers, and Sub-Logarithmic Degradation` |
| 1.4 | **Running Head / Short Title** | Optional | Abbreviated title for page headers ($\le 50$ chars). | `Confidence-Calibrated Multi-Expert Online Caching` |
| 1.5 | **Abstract** | Mandatory | Summary of research ($\le 250$ words). | Copy and paste the 242-word abstract from `paper/main.tex` (Abstract text prepared in Section 1.3 below). |

#### Abstract Text for Step 1.5:
> Online caching (paging) is a foundational problem in theoretical computer science and systems architecture. While recent advances in learning-augmented algorithms demonstrate that machine-learned predictions can bypass classical worst-case lower bounds, existing frameworks exhibit three critical limitations: (1) they assume a single monolithic predictor or treat predictions as uncalibrated point forecasts without uncertainty metrics; (2) they evaluate competitive ratios solely against the static best predictor in hindsight, failing in non-stationary environments where optimal predictor identities shift dynamically; and (3) they impose high per-request operational overheads unsuitable for line-rate execution. In this paper, we formulate and resolve the problem of Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching). We propose the Confidence-Discounted Eviction Barrier (CDEB) algorithm, a discrete deterministic caching scheme that dynamically tracks an ensemble of $M$ heterogeneous predictors emitting arrival forecasts alongside continuous, instance-level confidence scores $\gamma_{i,t} \in [0, 1]$. By coupling an adaptive exponential weight tracker with an $\alpha$-mixing regularizer and a confidence-gated phase-marking barrier, CDEB provably achieves: (1) $1$-consistency when advice is accurate; (2) strict $k$-robustness under arbitrary adversarial corruption; (3) an optimal closed-form deterministic Pareto trade-off $\rho(\lambda) = \lfloor \frac{k-1}{\lambda} \rfloor + 1$; and (4) bounded additive switching regret $O(S \cdot k)$ across $S$ non-stationary phase transitions. We further develop a randomized variant, RandCCME, achieving an expected competitive ratio of $O(1 + \min(\bar{\eta}_S^* / \text{OPT}, \ln k))$. We prove a matching adversarial lower bound demonstrating that our deterministic Pareto trade-off cannot be surpassed by any online caching policy. Empirical evaluations on synthetic Zipfian streams, multi-phase non-stationary traces, and adversarial stress sequences confirm that CDEB achieves a $10.3\%$ fault reduction over the best static predictor, a $28.8\%$ fault reduction over LRU, and sub-$15\,\mu\text{s}$ per-request servicing latencies measured via in-process hardware performance counters.

---

### Step 2: File Upload

| Step | File Designation | Requirement | File Path in Workspace | Expected Format |
| :---: | :--- | :---: | :--- | :--- |
| 2.1 | **Main Document** | Mandatory | `paper/main.pdf` | PDF (592 KB, compiled camera-ready document) |
| 2.2 | **LaTeX Source File (Tar/Zip)** | Conditional | `paper/main.tex`, `paper/references.bib` | LaTeX source and BibTeX archive |
| 2.3 | **Figure 1** | Optional (Included in PDF) | `figures/fig1_noise_tradeoff.png` | High-resolution PNG (300 DPI) |
| 2.4 | **Figure 2** | Optional (Included in PDF) | `figures/fig2_switching_tracking.png` | High-resolution PNG (300 DPI) |
| 2.5 | **Figure 3** | Optional (Included in PDF) | `figures/fig3_latency_scaling.png` | High-resolution PNG (300 DPI) |
| 2.6 | **Cover Letter** | Mandatory | `submission/cover_letter.md` | Markdown / Plain text |

*Note on ScholarOne File Processing:* Uploading `paper/main.pdf` as the "Main Document" allows ScholarOne to generate the proof directly without LaTeX compilation errors.

---

### Step 3: Attributes & Keywords

| Step | Field Label | Requirement | What the Field Means | Prepared Value |
| :---: | :--- | :---: | :--- | :--- |
| 3.1 | **Keywords** | Mandatory | Author keywords indexing the paper (3 to 6 keywords). | 1. `Online caching`<br>2. `Competitive analysis`<br>3. `Learning-augmented algorithms`<br>4. `Multi-expert tracking`<br>5. `Consistency-robustness trade-offs`<br>6. `Confidence calibration` |
| 3.2 | **ACM Computing Classification (CCS)** | Conditional | Subject categories under ACM CCS 2012. | - Theory of computation $\to$ Design and analysis of algorithms $\to$ Online algorithms<br>- Theory of computation $\to$ Design and analysis of algorithms $\to$ Caching and paging algorithms |

---

### Step 4: Authors & Institutions

| Step | Field Label | Requirement | What the Field Means | Status / Action Needed |
| :---: | :--- | :---: | :--- | :--- |
| 4.1 | **First Name** | Mandatory | Author's legal given name. | `Rajveersinh Vishal` |
| 4.2 | **Last Name** | Mandatory | Author's legal family name. | `Pardeshi` |
| 4.3 | **Email Address** | Mandatory | Author's active contact email. | `[AUTHOR INPUT REQUIRED: preferred contact email]` |
| 4.4 | **Institution / Affiliation** | Mandatory | Primary academic or organizational affiliation. | `Independent Researcher` |
| 4.5 | **Country / Region** | Mandatory | Author's country of residence. | `[AUTHOR INPUT REQUIRED: country / region]` |
| 4.6 | **ORCID iD** | Optional | Open Researcher and Contributor ID. | `[AUTHOR INPUT REQUIRED: ORCID iD, if applicable]` |
| 4.7 | **Corresponding Author** | Mandatory | Designated corresponding author checkbox. | Check: `Yes` (Rajveersinh Vishal Pardeshi) |

---

### Step 5: Reviewers (Suggested & Excluded)

*The Computer Journal* allows authors to suggest independent scholarly peer reviewers with no conflicts of interest. Below are genuine, prominent researchers in online algorithms, learning-augmented caching, and competitive analysis who have published foundational work in this exact domain:

| Step | Reviewer Name | Institution | Domain Expertise | Conflict of Interest |
| :---: | :--- | :--- | :--- | :--- |
| 5.1 | **Prof. Debmalya Panigrahi** | Duke University, USA | Online algorithms, multi-prediction covering, caching. | None. Unaffiliated. |
| 5.2 | **Dr. Thodoris Lykouris** | MIT Sloan / Cornell, USA | Foundational learning-augmented caching theory. | None. Unaffiliated. |
| 5.3 | **Dr. Alexander Wei** | UC Berkeley, USA | Primal-dual online caching with predictions. | None. Unaffiliated. |
| 5.4 | **Excluded Reviewers** | Optional | Any reviewers with known conflicts. | `[AUTHOR INPUT: None]` |

*Note:* ScholarOne requires email addresses for suggested reviewers. The author may look up public faculty directory emails prior to submitting or skip this optional step.

---

### Step 6: Details & Comments (Declarations)

| Step | Field Label | Requirement | Prepared Value |
| :---: | :--- | :---: | :--- |
| 6.1 | **Cover Letter** | Mandatory | Paste contents of `submission/cover_letter.md`. |
| 6.2 | **Publishing Option (Open Access vs Subscription)** | Mandatory | Select: **Standard Subscription Route** (Verified **$0.00 / Zero Mandatory APC**). |
| 6.3 | **Funding Information** | Mandatory | Enter: `This research received no external grant or institutional funding.` |
| 6.4 | **Conflict of Interest** | Mandatory | Enter: `The author declares that they have no competing financial or non-financial interests.` |
| 6.5 | **Data Availability** | Mandatory | Enter: `All synthetic trace generators and empirical datasets are fully reproducible and available in the project repository.` |
| 6.6 | **Manuscript Statistics** | Mandatory | - Number of Pages: `12`<br>- Number of Words: `~6,200`<br>- Number of Figures: `3`<br>- Number of Tables: `3` |
| 6.7 | **Dual Submission Confirmation** | Mandatory | Confirm: `[AUTHOR ACTION REQUIRED: confirm manuscript is not under consideration elsewhere]`. |

---

### Step 7: Review & Submit (Final Author Action)

1. **Inspect PDF Proof:** Click "View HTML proof" or "View PDF proof" generated by ScholarOne.
2. **Verify Layout:** Confirm that Figure 1, Figure 2, and Figure 3 appear clearly and that all equation symbols render properly.
3. **Submit Button:** Click the final "Submit" button.

> **CRITICAL PROTOCOL REMINDER:** The AI agent will NEVER click the final submission button or transmit the paper on your behalf. The final submission must be personally verified and authorized by the author.
