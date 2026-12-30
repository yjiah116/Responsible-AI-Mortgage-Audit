# Responsible AI and Model Risk in U.S. Mortgage Lending

**Yukari Jiah Teranishi** · Independent research project  
Master of Science in Business Analytics 
George Washington University Graduated Fall 2026 Semester

[Executive brief](Executive-Brief.pdf) · [Research paper](Research-Paper.pdf) · [Model risk audit](Model-Risk-Audit.pdf) · [Slides](Presentation.pdf) · [Offline dashboard](Dashboard.html)

## Why I chose this project

I took DNSC 6330 — Responsible Machine Learning in Spring 2026 at George Washington University. After graduating that fall, I wanted to apply what I had learned to an independent research project.

This study gave me a way to connect fairness and AI governance with my interest in technology risk and consulting. One model risk question guided the audit. If a model performs better overall, what else would I need to know before recommending it?

One result made the question concrete. **Both models missed all 460 recorded positives among 1,139 manufactured-home applications.** The random forest ranked cases within that segment reasonably well, with a ROC AUC of .856. Yet every score fell below its classification cutoff.

## What I studied

I compared a three-field logistic regression with a nine-field random forest using 2024 Home Mortgage Disclosure Act (HMDA) data from Virginia, Maryland and Washington, DC. The study used 120,122 training applications and 25,740 validation applications.

The models tried to reproduce historical decisions. An origination or an approval the applicant did not accept counted as positive. A denial counted as negative. These records cannot tell us whether someone would have repaid a loan or whether a decision was justified.

![Average precision for denials across the three-field and nine-field models. The table below summarizes the two primary models and the majority rule.](docs/ranking.svg)

| Validation measure | Majority rule | A · Logistic regression | B · Random forest |
|---|---:|---:|---:|
| Average precision for denials | .1004 | .2646 | .6045 |
| Balanced accuracy | .5000 | .6476 | .7675 |
| Within-lender ROC AUC | .5000 | .5816 | .8008 |
| Brier loss | — | .07892 | .05829 |
| Missed historical positives | 0 | 4,568 | 1,897 |

Predicting a positive outcome for everyone would have achieved 89.96% accuracy and missed every denial. Average precision shows how reliably the models placed denials near the top of the ranking. With logistic regression held fixed, the six added fields raised average precision from .2646 to .5334. The comparison with the forest also changes the algorithm.

## Why I kept all five rejections

Removing construction method helped the model identify 165 positives it had missed in manufactured housing. It also added 348 misses for site-built homes. **That left 183 more missed positives overall.** For me, the question was whether I could recommend a change without accounting for those additional errors.

Four of the five interventions met their own target. All five exceeded a shared limit on widening subgroup error gaps when reported property value and combined loan-to-value ratio were removed together in a synthetic test. I kept the original criteria and accepted all five rejections. No model advanced.

| Question | What the audit found |
|---|---|
| Did a single lender explain the housing result? | One lender accounted for 46.53% of the segment. The 123 lenders represented 4.14 effective contributors by volume. After excluding the largest, every remaining classification was still negative. |
| Did average predictions agree with observed outcomes across groups? | For the reconstructed benchmark, the mean predicted positive rate exceeded the observed rate by 5.87 percentage points for Black applicants and fell short by 2.37 points for White applicants. The difference warrants review. It does not identify a cause. |
| How much did the forest depend on reporting? | Replacing reported debt-to-income ratios with the unavailable category changed 91.63% of eligible classifications in a synthetic stress test. It cannot tell us how often reporting fails or when the field became available. |
| Could I isolate the effect of demographic weighting? | No. M4 combined training exclusions with weighting. There was no exclusion-matched unweighted comparison. |

## How to review the work

Start with the [two-page brief](Executive-Brief.pdf). Slides 4, 9 and 10 explain the housing result, the five decisions and the limits of the weighting experiment. The [editable presentation](Presentation.pptx) contains the same material. To explore the charts, download the repository and open `Dashboard.html` locally with JavaScript enabled.

[Model card](docs/Methods.md#model-card) · [Data card](docs/Methods.md#data-card) · [Hypotheses](docs/Methods.md#hypothesis-dispositions) · [Controls and evidence](docs/Evidence.md) · [Reproducibility guide](docs/Reproducibility.md)

![The study used isolated development data. Only selected aggregates passed into this portfolio. The records, fitted models and private analyses remain separate.](docs/Architecture.svg)

The [aggregate results](evidence/results.json) support selected arithmetic checks. From a clean copy containing exactly the 19 files, run `python -I -B verify.py` (tested with Python 3.12.4). Extra files or changed line endings can cause a deliberate failure. The verifier uses the standard library and does not train or load a model.

## Scope and authorship

The study closed after 339 fit attempts. A-LR-R1 is a reconstruction of the original logistic benchmark, whose fitted object was unavailable. Earlier summaries exposed aggregate 2024 test labels. No final test ran. The 2025 temporal holdout remained reserved at record level. Both partitions remain restricted, and temporal generalization (H5) is untested. Independent methodological and custody reviews remain outstanding. The work offers no approval for underwriting, independent validation or compliance opinion.

I set the research direction, approved the methods and decision criteria, reviewed the results and decided to close the study at development evidence. I used GitHub Copilot Chat and Codex to help write and troubleshoot code, analyze results and prepare the written and visual materials. DNSC 6330 provided the academic foundation. I developed this project individually after graduation.
