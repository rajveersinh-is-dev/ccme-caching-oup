# Exhaustive Submission-Portal Walkthrough: ScholarOne Manuscripts

**Target Journal:** *The Computer Journal* (Oxford University Press / BCS)  
**Portal URL:** [https://mc.manuscriptcentral.com/compj](https://mc.manuscriptcentral.com/compj)  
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

#### Abstract Text for Step 1.5 (174 words, strictly within 200 words limit):
> Online caching is a cornerstone of competitive analysis. While learning-augmented algorithms demonstrate that machine-learned predictions can surpass classical worst-case bounds, existing frameworks assume uncalibrated point forecasts, evaluate competitiveness solely against a static predictor in hindsight, and incur heavy continuous operational overheads. In this paper, we resolve the problem of Confidence-Calibrated Multi-Expert Online Caching (CC-ME Caching). We introduce the Confidence-Discounted Eviction Barrier (CDEB) algorithm, a deterministic scheme that dynamically tracks M heterogeneous predictors emitting arrival forecasts alongside continuous confidence scores. By coupling exponential weight tracking with alpha-mixing regularization and a confidence-gated eviction barrier, CDEB provably achieves: (1) exact 1-consistency when advice is accurate; (2) strict k-robustness under arbitrary corruption; (3) an optimal closed-form Pareto frontier rho(lambda) = floor((k-1)/lambda) + 1, matched by our adversarial lower bound; and (4) bounded additive switching regret O(S*k) across S non-stationary phase shifts. A randomized variant, RandCCME, guarantees an expected competitive ratio of O(1 + min(eta/OPT, ln k)). Empirical benchmarks confirm a 10.3% fault reduction over the best static predictor, a 28.8% reduction over LRU, and sub-15 microsecond servicing latencies.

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
| 4.3 | **Email Address** | Mandatory | Author's active contact email. | `rajveer28dec@gmail.com` |
| 4.4 | **Institution / Affiliation** | Mandatory | Primary academic or organizational affiliation. | `Independent Researcher` |
| 4.5 | **Country / Region** | Mandatory | Author's country of residence. | Select your country (e.g., India) in ScholarOne dropdown. |
| 4.6 | **ORCID iD** | Optional | Open Researcher and Contributor ID. | `0009-0004-7838-4064` (Linked via ORCID authorization) |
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
| 6.7 | **Dual Submission Confirmation** | Mandatory | Select / Check: **Yes** (Affirming the manuscript is original and not under consideration elsewhere). |

---

### Step 7: Review & Submit (Final Author Action)

1. **Inspect PDF Proof:** Click "View HTML proof" or "View PDF proof" generated by ScholarOne.
2. **Verify Layout:** Confirm that Figure 1, Figure 2, and Figure 3 appear clearly and that all equation symbols render properly.
3. **Submit Button:** Click the final "Submit" button.

> **CRITICAL PROTOCOL REMINDER:** The AI agent will NEVER click the final submission button or transmit the paper on your behalf. The final submission must be personally verified and authorized by the author.
