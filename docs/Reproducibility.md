# Verifying the mortgage audit portfolio

Yukari Jiah Teranishi · Independent research project · December 2026

[Portfolio](../README.md) · [Methods](Methods.md) · [Evidence](Evidence.md)

## Verify the files offline

You can check file integrity, compare the dashboard with the underlying numbers and reproduce selected calculations without access to any mortgage records. Start with a clean copy of the 19 files. The verifier was tested on Python 3.12.4 with third-party imports disabled.

1. Extract the package into an empty folder. Keep hidden files such as `.gitattributes` and preserve line endings. Compare the package checksum with a separately trusted release record, if available. Review the verification script before running it.
2. From the directory containing `README.md`, run `python -I -B verify.py` with Python 3.10 or later. On Windows, you can use `py -3 -I -B verify.py`. Python’s standard library is sufficient. The script needs no account, network, estimator or data path.
3. Expect the verifier to confirm 18 file checksums, the dashboard data, selected calculations and the slide count of 11. The nineteenth file is the checksum list. The verifier ignores a top-level `.git` directory. Unexpected files, hidden system metadata and changed line endings can cause a failure. If a check fails, compare with a trusted original before making changes.
4. Open `Dashboard.html` locally with JavaScript enabled. Switch between performance metrics, compare the group gaps and select each model under Lenders. Then explore five stress scenarios and the five interventions. All views use stored aggregates. No new scores are generated.

A matching checksum shows that a file agrees with the supplied list. The list alone cannot establish who produced the files. The dashboard checks its inline script against a hash and blocks external resource downloads. Following a reference in the paper opens the cited source.

## Check the arithmetic

| Check | Calculation |
|---|---|
| Denial reference | 2,585 / 25,740 = 10.04%. |
| A balanced accuracy | 1 − (1,312 / 2,585 + 4,568 / 23,155) / 2 = .6476. |
| B forest AP gain | .60445591 − .26455643 = .33989948. |
| Common-case refit | .61825 − .61812 ≈ .00013. Both estimates use the same 25,132 applications. |
| Observed Black–White FNR gap for A | .21793157 × 100 = 21.79 percentage points. Use 3,661 and 12,863 historical positives as the respective bases. |
| Synthetic loss of DTI | 17,573 / 19,179 ≈ 91.63% changed. |
| Additional M1 false negatives | 2,080 − 1,897 = 348 − 165 = 183. |
| M5 redistribution | 1,897 − 1,708 = 189 fewer misses. 1,015 − 990 = 25 more false positives. |

Use the [aggregate results](../evidence/results.json) to check totals, rates and differences, redraw charts or compare the dashboard numbers. Rounding can affect the final decimal place. These summaries cannot reproduce the precision–recall curves, lender resampling, institution-specific support, individual explanations or model training. Arithmetic checks alone do not establish whether the estimates are valid.

## What the historical evidence establishes

- **Fit budget.** Five searches of 53 attempts, three fixed ablations and 51 unsaved or interrupted attempts accounted for 319 starts. Mitigation added 15 grouped fits and four full-training fits. M5 reused existing scores. One reconstruction brought the total to **339 of 339**.
- **Reconstruction.** The original fitted A model was discarded. Matching the 12 score tiers required unchanged mapped input cells, deterministic scores within each cell, unique cell counts and the complete archived precision–recall sequence. A curve alone cannot assign an individual score. A-LR-R1 matched 33 numerical outputs and 23 supported subgroup rows. Saving and reloading it confirmed repeatability only for this reconstruction.
- **Software.** Local checks matched 21 package versions and 9,005 installation hashes. Gaps in provenance, dependency advisories and the absence of a separately verified clean build limit confidence. The public verifier never loads a model or rebuilds the research environment.
- **Private evidence.** Research code, sensitive support tables, training logs, private plans, partition manifests and interview notes stay outside the portfolio. A new study or any access to restricted records would require separate decisions. Neither holdout was evaluated. H5 remains untested.

## Version and attribution

**Suggested citation**

Teranishi, Y. J. (2026). *Responsible AI and Model Risk in U.S. Mortgage Lending*. Independent research project, December 2026, version 8.2. For a particular estimate, identify the document, page, evidence ID and metric. Permission to redistribute materials is a separate question.

I directed the study and approved the methods, acceptance criteria and decision to close without advancing a model. I used GitHub Copilot Chat and Codex for help with implementation, troubleshooting, analysis, writing and presentation. The research grew out of DNSC 6330 — Responsible Machine Learning at George Washington University. I developed the independent project after graduation. The course and university identify my academic background. They do not imply institutional sponsorship or endorsement.
