# Evidence behind the mortgage audit

Yukari Jiah Teranishi · Independent research project · December 2026

[Portfolio](../README.md) · [Aggregate JSON](../evidence/results.json) · [Verification guide](Reproducibility.md)

Use S1–S8 to trace a claim in the brief, slides, dashboard or audit report to the paper and the [aggregate results](../evidence/results.json). The first page of each PDF counts as page 1. The JSON retains up to eight decimal places for most estimates. Charts and text round for readability. Some conclusions require the accompanying interpretation in the paper.

| ID | Evidence and scope | Where to check | Limits |
|---|---|---|---|
| S1 | E1 and E2 compare two feature sets across three model families. 120,122 training records, 25,740 validation. | Paper pp. 3–6. `performance` entries with `experiment` E1 or E2, `positive`, `denied`, `majority` and `grouped_selection`. [Ranking](ranking.svg). | The same validation cases informed the cutoffs. |
| S2 | A-LR-R1 reconstruction checks and manufactured-home classifications for both models. | Paper pp. 7, 13. `home` and `cutoff_ties_A`. Audit F02, F07. | Missing original artifact. With no positive predictions, the segment fails the support rule for a comparative interval. |
| S3 | Demographic gaps, signed calibration errors and lender comparisons. | Paper pp. 6–8. `contrasts`, `calibration_A`, `B_black_white`, `A_selection_ratio`, `lender` and `within_pair_share`. [Gap plot](gaps.svg) and [AUC](lenders.svg). | The intersection is exploratory. Review lender concentration where flagged. Separate intervals cannot test a paired change. |
| S4 | E3 LTV ablations, E4 label restriction and E5 conventional-only sensitivity. | Paper p. 9. `performance` E3–E5, `common_action13_B_forest_ap` and `common_action13_difference`. | In E5 only ordering and classifications agreed on retained applications. Exact probability equivalence is unknown. |
| S5 | How the forest used debt-to-income ratio (DTI). | Paper p. 10. `DTI` gives absolute share and losses in AP. | Changing the reference sample or shuffling correlated fields can change the explanation. |
| S6 | Synthetic changes to reported fields. | Paper p. 10. `synthetic` lists the scenario, eligible count, total changed and share. [Stress figure](stress.svg). | Eligible cases overlap and differ by test. The rates cannot estimate real outages. |
| S7 | How M1–M5 performed against the 34 criteria. | Paper p. 11. `mitigations`, `M4_design`, audit F05. The paper reports error redistribution and the common stress test separately. | Passing a targeted benefit does not qualify a candidate. |
| S8 | Internal technical checks, synthetic uncertainty experiments and closure. | Paper p. 13. Audit F04, F06 and F07. `simulation`, `fit_attempts` and `H5`. | Simulation results do not measure temporal performance. Security and governance issues remain open. |

## Reading the data

- The 18 entries in `performance` cover six primary evaluations, three logistic comparisons of LTV reporting, six evaluations after removing approvals that applicants did not accept, and three conventional-only evaluations. Boosted means XGBoost. Each row gives the unweighted sample size, denial share, AP, AUC, Brier loss, balanced accuracy, false positives and false negatives.
- `contrasts` gives six group comparisons on three measures. Multiply the gap and bounds by 100 for percentage points. `group_base` and `ref_base` are the relevant denominators. Use denials for the false positive rate (FPR) and historical positives for the false negative rate (FNR). A `review` flag signals a concentration concern. The forest’s separate Black–White comparison uses its own cutoff.
- `home` covers all manufactured-home applications in validation. `positive_decisions_A` and `positive_decisions_B` count the models’ positive classifications. `historical_positive` counts the positive outcomes on record. The segment AUC refers to the forest.
- `benefit` records whether an intervention met its own goal. `decision` also accounts for shared requirements. M5 retained the forest scores and changed only the cutoff. Its AP was therefore unchanged.

## What remains uncertain

The synthetic mean-difference exercise used 1,000 populations per setting. At nominal 95%, coverage was 94.1% with 60 shared and 20 unique lenders per period and 77.4% with four shared and two unique. A second tied-score simulation over 500 populations per design yielded 81.4% coverage for AP change and 82.0% for FNR-gap change in the sparse design. Its fixed resampling plan limits generalization. The sparse design falls below the subgroup lender floor. These are illustrations of undercoverage, unrelated to actual temporal performance.

The paper lists the academic sources. The project retains source receipts privately. The portfolio excludes individual predictions, lender identifiers, fitted pipelines and private evidence paths. It contains no holdout evaluation.

### How to read the supporting fields

- `home` also gives lender concentration. The 123 lenders contributed different numbers of applications, equivalent to 4.14 equally sized lenders by volume. One lender accounted for 46.53%. Removing that lender without changing scores left every remaining classification negative.
- `calibration_A` compares 4,385 applications from Black applicants with 13,967 from White applicants. Signed bias is the mean predicted probability of a positive outcome minus the observed share. A positive number indicates overprediction. Multiply by 100 for percentage points. The Brier loss difference also reflects outcome mix. The two intervals apply separately.
- `majority` uses the 108,055 positives among 120,122 training applications and the corresponding validation counts. `grouped_selection` reports the training-fold means, the standard error for the leading model and the one-standard-error floor. The methods guide explains the order of preference.
- S1–S8 refer to sections of this index. Paper page 12 gives the hypothesis dispositions and page 14 lists the scholarly references. See [the cards and hypotheses](Methods.md) and [the aggregate data](../evidence/results.json).

## Governance and evidence map

Each status applies to the specific control and evidence listed. This mapping describes what the study checked and where a reviewer would need further evidence. It carries no certification or independent assurance.

| State | Meaning for this review |
|---|---|
| Verified | A specific check passed against retained evidence or the proposed files. The result says nothing about continued operation. |
| Documented | A procedure or record describes earlier work. The underlying process was not repeated during this review. |
| Proposed | A future safeguard or response is specified. Implementation has not been demonstrated. |
| Unassessed | The evidence or independently authorized reviewer required to judge effectiveness was unavailable. |

### NIST AI RMF 1.0

The voluntary [NIST AI Risk Management Framework](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) provides four functions for organizing the questions a reviewer would ask.

| Function | Research activity | Evidence and state | Remaining decision |
|---|---|---|---|
| Govern | Define the permitted use, decision authority and scope of exceptions. | S7–S8, F06. Documented. | The project owner must retain the limits on use and obtain review for any new work. |
| Map | Identify the outcome, study population, affected groups and reporting dependencies. | Data and model cards, S1–S2, F01. Documented. | The data owner needs evidence of when fields were available and whether a new population is comparable. |
| Measure | Compare conditional errors, calibration, ranking scopes and stress results. | S1–S6, F02–F05. Verified for selected aggregate arithmetic and release consistency. | Independent methods review, interval performance and new-lender transfer remain open. |
| Manage | Apply the rejection rules and prevent operational use. | S7, F05. Verified for the recorded decisions and the shared S03 calculation. | Any reconsideration needs new authority and prospective evidence. |
| Manage | Monitor a future population, log exceptions and stop unsuitable comparisons. | Monitoring recommendations below. Proposed. | Assign responsibilities and resources before any future study. |

### Federal Reserve SR 26-2

The [April 17, 2026 letter](https://www.federalreserve.gov/supervisionreg/srletters/sr2602.htm) supersedes SR 11-7 and SR 21-8. It describes particular relevance for Federal Reserve-regulated banking organizations above $30 billion in total assets. The [interagency attachment](https://www.federalreserve.gov/supervisionreg/srletters/SR2602a1.pdf) is used here for a proportional research comparison. This educational project asserts no institution-specific supervisory status.

| Reference | Research analogy | Evidence and state | Boundary |
|---|---|---|---|
| III · Risk and effective challenge | Identify material issues and decide which require escalation. | S8, F06. Independent review unassessed. | An independent reviewer must assess the work separately. |
| IV · Development and use | Intended use, historical outcome, eligible fields, performance tests and technical limits. | S1–S4, model and data cards. Documented. | Input timing and real use remain unresolved. |
| V · Validation and monitoring | Outcomes analysis, benchmark comparison, sensitivity and generalization limits. | Aggregate evidence verified for selected checks, S1–S7. Future monitoring proposed. | No independent validation. No final confirmation or temporal result. |
| VI · Governance and controls | Record the reconstruction, attempt ceiling, release inventory and residual risks. | S8. Ledger reconciliation and package checks verified within scope. Access, retention and recovery effectiveness unassessed. | Public hashes alone cannot authenticate origin or confer permission. |
| VII · Third parties | Consider risks introduced by external software and inputs. | Local dependency inventory documented. Separate supplier review unassessed. | An inventory is only an analogy here. No vendor lending model was evaluated. |

**Historical context.** Earlier reading included [NIST’s 2023 adversarial ML report](https://csrc.nist.gov/pubs/ai/100/2/e2023/final). A [2025 edition](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) is available. The [CFPB withdrawal list](https://www.consumerfinance.gov/compliance/guidance/withdrawn-guidance/) identifies withdrawal of Circular 2022-03 on May 12, 2025. That circular is historical context only. These notes describe references checked for this revision. They give no legal advice.

### Consolidated findings and recommended responses

The seven findings remain open. P1 issues prevent broader use. P2 issues call for further evidence before extending the interpretation. The responsibilities below are recommendations. The study did not appoint reviewers to these roles.

| Finding | Evidence and consequence | Proposed control and responsible role | Residual issue |
|---|---|---|---|
| F01 · P1 · Target and timing | S1, S5. The model may rely on how applications are reported. | Data owner checks the source and timing of each field. | The records do not show all steps in the decision or establish label quality. |
| F02 · P1 · Segment and cutoff | S2. Both models missed every manufactured-home positive. A had 15,350 ties at the cutoff across validation. | Model owner tests score precision and checks lender concentration and sample support. | Uniform classifications prevent supported comparisons in this segment. |
| F03 · P1 · Competing outcomes | S3. The FPR gap reversed sign. Mean prediction errors differed in direction. | Methods reviewer examines paired differences and documents error costs by group. | Causes remain unknown. Validation informed selection. |
| F04 · P1 · Generalization | S3, S8. Only 1.17% of opposite-label pairs share a lender. | Reviewer checks effective support, uncertainty and transfer conditions. | H5 untested, coverage limitations. |
| F05 · P1 · Reporting failure | S5–S7. Every intervention breached the shared stress rule. | Data steward tests joint reporting loss and stops scoring if required inputs are unavailable. | The P2 concern is sensitivity to the choice of reference data. |
| F06 · P1 · Governance | S8. Independent review, custody and release decisions were outstanding at study closure. | Owner and custodian record retention, access, rights and disclosure decisions. | Combining releases may expose more information. Recovery remains unverified. |
| F07 · P1 · Reproducibility | S2, S8. The original A model is missing and the historical build is only partially authenticated. | A reproducibility lead verifies software sources and witnesses a replay. | Exact original probabilities remain unavailable. |

### Monitoring recommendations for any new authorized study

No live monitoring is in place. If a new study is authorized, define who can suspend it, how often checks run and how to escalate issues. Repeat the checks for each new cohort, material input change or version.

- Stop a comparison when field meaning, timestamp, cohort authority or the signed inventory changes. Require a data-steward decision.
- Present denominators, signed calibration error, FPR and FNR together. Investigate an absolute selection or conditional-error gap of at least five points or a selection ratio below .80. Suppress unsupported cells and document unresolved concentration. No threshold adjustment follows automatically.
- Recheck the fraction of decisions tied at the cutoff. Any unintended classification change blocks technical replay. Record the cause and independent disposition.
- Reconcile new source digests, dependencies, disclosures and recovery evidence at every material change. Withdraw reliance if the authorized boundaries no longer hold.

### Shared stress result

S03 compared each intervention’s additional absolute FNR-gap widening against the baseline forest under the same synthetic loss of value and LTV reports. The limits were 1 pp for main groups and 2 pp for intersections. The entries are the worst supported differences, in percentage points. The group attaining a maximum may differ across columns or methods.

| Arm | Main | Intersection | Own benefit | Disposition |
|---|---:|---:|---|---|
| M1 | 3.05 | 4.18 | pass | Rejected |
| M2 | 4.01 | 3.15 | pass | Rejected |
| M3 | 2.59 | 3.82 | pass | Rejected |
| M4 | 3.07 | 4.69 | fail | Rejected |
| M5 | 3.71 | 6.21 | pass | Rejected |

M4 excluded unsupported categories before applying demographic weights in each training fold and on the full training set. Without an exclusion-matched unweighted comparison, the analysis cannot isolate weighting alone. Meeting four individual targets left all five rejections in place.
