# Empirical Benchmark Summary: CC-ME Caching

**Execution Environment:** Python 3.14 on Windows Performance Counter
**Date:** 2026-10-18 12:28:50

## 1. Prediction Noise & Robustness Trade-off (Exp 1)

| Noise Scale ($\sigma$) | Bélády OPT | CDEB (Proposed) | RandCCME (Proposed) | BlindOracle | Robust Lykouris | LRU Baseline |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 0.0 | 463 | 650 (1.404) | 651.0 (1.406) | 463 | 742 | 814 |
| 5.0 | 463 | 656 (1.417) | 656.6 (1.418) | 464 | 742 | 814 |
| 15.0 | 463 | 701 (1.514) | 701.0 (1.514) | 465 | 745 | 814 |
| 30.0 | 463 | 716 (1.546) | 713.6 (1.541) | 479 | 749 | 814 |
| 60.0 | 463 | 725 (1.566) | 726.8 (1.570) | 515 | 760 | 814 |
| 120.0 | 463 | 737 (1.592) | 740.0 (1.598) | 603 | 773 | 814 |
| 250.0 | 463 | 763 (1.648) | 764.4 (1.651) | 702 | 784 | 814 |

## 2. Non-Stationary Predictor Switching (Exp 2)

- **Bélády OPT Faults:** 569
- **LRU Faults:** 1235 (Competitive Ratio: 2.170)
- **Static Predictor 0 Faults:** 980 (CR: 1.722)
- **Static Predictor 1 Faults:** 1010 (CR: 1.775)
- **Dynamic CDEB (Proposed) Faults:** **879** (CR: **1.545**)
- **Advantage over best static predictor:** **10.3% reduction in faults**
- **Advantage over LRU:** **28.8% reduction in faults**

## 3. High-Resolution Servicing Latency (Exp 4)

| Cache Capacity ($k$) | Mean Servicing Latency ($\mu$s) | Std Dev ($\mu$s) | Throughput (requests/sec) |
| :---: | :---: | :---: | :---: |
| 10 | 6.05 | 0.13 | 165,212 |
| 25 | 8.11 | 0.27 | 123,376 |
| 50 | 10.69 | 0.25 | 93,533 |
| 100 | 14.54 | 0.25 | 68,763 |
| 200 | 17.45 | 0.35 | 57,292 |
| 500 | 3.68 | 0.15 | 271,469 |
