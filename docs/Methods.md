# How the models were compared

Yukari Jiah Teranishi · Responsible AI and Model Risk in U.S. Mortgage Lending · December 2026

[Portfolio](../README.md) · [Evidence index](Evidence.md) · [Reproducibility](Reproducibility.md)

The first question in this study was how closely a model could reproduce historical decisions. The second was whether a change that improved the overall score also reduced errors for the groups most affected. The cards below define the benchmark and the population. The remaining sections describe how the comparisons were made.

## Model card

**A-LR-R1 · Reconstructed logistic regression · Retrospective research only**

| Field | Research specification |
|---|---|
| Purpose | Compare rankings, classifications and errors against recorded outcomes for home-purchase applications in three jurisdictions. |
| Status | One authorized reconstruction after the original fitted object was discarded. The study closed without freezing a model or conducting external or independent validation. |
| Inputs | Loan type, construction method and number of units (one or multiple). Encoding yielded eight columns. Demographics, identifiers, outcomes and reasons for denial were excluded. |
| Output | Probability of a historical positive. The original rule classified an application as positive when p ≥ 0.9271600666290472. Requiring p to exceed the cutoff would change 15,350 validation classifications. |
| Estimation | Logistic regression with L2 regularization, C = .1 and no class weighting. The study used the probabilities returned by the model. |
| Development results | Denial AP .2646, pooled ROC AUC .6716, within-lender AUC .5816, Brier .07892 and balanced accuracy .6476. S1–S3 describe the population and uncertainty. |
| Key limitations | A missed all 460 positives in the manufactured-home segment. Calibration and conditional errors varied across groups. Concentrated lender contributions and many scores at the cutoff limit interpretation. |
| Comparison | The expanded random forest helped test reliance on reported fields. All five proposed changes (M1–M5) failed a shared requirement. |
| Excluded uses | Underwriting, denial reasons, pricing, applicant advice, institutional comparisons, individual scoring or legal conclusions. No temporal or unseen-lender claim. |
| Responsibility | I approved the scope and methods and accepted closure without selecting a model. Independent methodological review and a separate data-custody decision remained outstanding at closure. Any new study needs separate approval. |

**What the reconstruction establishes**

A-LR-R1 matched 33 archived numerical outputs and 23 supported subgroup rows. Inferring the earlier ordering required an unchanged population and feature mapping, one deterministic score per input cell, the complete precision–recall sequence and a unique match between the sizes of 12 score tiers and the mapped cells. The curve alone cannot assign scores to individual applications. The original probability vector is unavailable.

## Data card

**Regional 2024 HMDA development data · application level**

- **Source and purpose.** Public modified loan/application register disclosures. See the [public field descriptions](https://ffiec.cfpb.gov/documentation/publications/loan-level-datasets/lar-data-fields) and [reporting guide](https://files.ffiec.cfpb.gov/documentation/2024-hmda-fig.pdf). Reporting fields do not establish when information entered a lending decision. Repeated applicants cannot be identified reliably.
- **Eligible applications.** First-lien purchases of a principal residence in Virginia, Maryland or Washington, DC. HMDA actions 1, 2 and 3 were eligible. Excluded applications include withdrawals and incomplete files. The findings apply to this selected population.
- **Development sample.** The training set contained 120,122 applications. The five training folds together contained 108,055 positives. Of 25,740 validation applications, 23,155 were positive and 2,585 were denials. The portfolio omits individual records, lender identifiers and split memberships.
- **Demographics.** The retrospective audit used derived race, sex, ethnicity and age under the support and suppression rules below. Only M4 used derived race to calculate training weights. The estimator received numeric weights. No model used demographic fields to score an application.
- **Limitations.** Public modifications, reporting categories, unknown and exempt states, product mix, decision timing and lender concentration can influence associations. Reported DTI bands remained categorical. An unavailable token denotes an observed reporting state, not a borrower characteristic.
- **Handling.** Later work used isolated training and validation files. Earlier summaries included aggregate 2024 test labels, limiting independence. No final confirmation took place. The 2025 records remained reserved. Both holdouts remain restricted. Custody, retention, backup recovery and review across releases were unresolved at study closure.
- **Scope of reporting.** Only selected historical summaries and synthetic responses appear here. The outcome measures past decisions. It cannot establish default risk, suitability or why an individual application was denied.

## Hypothesis dispositions

| Entry | Development conclusion |
|---|---|
| H1 · Model families | Both tree methods achieved higher observed denial AP than logistic regression with the same feature set. The gain was smaller for A. Variation among training folds and selection on development data make this an exploratory result. |
| H2a · Selection | The A Black–White ratio of .724 triggered investigation. The planned frozen confirmation was not conducted. |
| H2b · Conditional errors | The Black–White false positive rate gap changed sign while the false negative rate gap narrowed. The Black female versus White male false negative rate gap of +26.62 pp for A is exploratory. No formal parity determination was made. |
| H3 · Feature sets | B improved historical ranking and aggregate probability loss. Reporting dependence limits transfer. The logistic-to-logistic AP change was +.2688. |
| H4 · Mitigation | M4 missed its target for reducing the absolute Black–White false positive rate gap. Four interventions met their own goals. All five were rejected. The rejections do not imply that the interventions had no effect. |
| H5 · Time | Untested. No freeze, 2024 confirmation or 2025 temporal result. |
| H6 · Action 2 | On the same applications, original and refitted forest AP were .61812 and .61825. The interval for the difference spans zero, so the incremental change is inconclusive. The models disagreed on 324 classifications. |

### How the selection rule was applied

| Training-fold denial AP | Logistic | Forest | XGBoost | Best mean less one SE | Preferred family |
|---|---:|---:|---:|---:|---|
| A | .26411 | .28005 | .27996 | .18759 | Logistic |
| B | .53364 | .59209 | .59348 | .53871 | Forest |

Subtracting the standard error of the highest mean AP from that mean gives the eligibility floor. The standard error uses the sample standard deviation of five fold scores divided by the square root of five. For A, logistic regression qualified. For B, the forest cleared .53871 and logistic regression fell short. The rule chooses a simpler model among eligible alternatives. It cannot establish statistical equivalence.

The training majority was positive. Assigning that outcome to everyone would yield 89.96% validation accuracy, zero denial recall and 50% balanced accuracy. With a constant score, AP equals the denial share of 10.04%, and tied pairs give .5 AUC. These figures come directly from counts.

### M4 and the limits of interpretation

Each of the five training folds and the full training set had its own eligibility check. A category needed at least 100 cases overall, at least 30 of each class and at least 20 lenders per class. When a category failed, both outcome cells were excluded from that fitting portion.

For each retained application in group g and class y, the weight was proportional to n(g) × n(y) / [N × n(g,y)]. N counts the eligible applications in that portion. Weights were normalized to a mean of one. Preprocessing used the retained applications without weights. Validation did not determine the weights. Evaluation covered the original validation population without weighting.

**Why this matters.** M4 changed both the training population and its weights. There was no exclusion-matched unweighted comparator. The study cannot isolate weighting alone. Counts withheld under the disclosure rules remain suppressed. The limited authorization for demographic weighting has expired.

## Which outcomes count as positive?

The 2024 HMDA public loan/application register uses applications as the unit of observation. One person may appear more than once. The geographic and product restrictions in the data card limit generalization. The [2024 reporting guide](https://files.ffiec.cfpb.gov/documentation/2024-hmda-fig.pdf) defines the action codes.

The 25,740 validation cases comprised 22,547 originations (action 1), 608 approvals that applicants did not accept (action 2) and 2,585 denials (action 3). The first two actions count as positive. The last counts as negative. All other actions fall outside the comparison. Nothing in these labels determines affordability, repayment or the merits of a decision.

## Design and transformations

1. The original stratified application split used seed 42. Model selection followed the split. Only the development partitions contribute model results to this portfolio.
2. Primary A uses loan type, construction method and units grouped into one versus multiple. Primary B adds amount, income, property value, reported combined loan-to-value (LTV), term and categorical debt-to-income ratio (DTI). Protected characteristics, denial reasons, institution keys and target fields are excluded from prediction features. The limited M4 race-derived weights were an authorized training-only intervention.
3. The study estimated transformations on each training portion. Sparse one-hot encoding ignored unfamiliar categories at prediction time. Numeric inputs used training medians, with scaling for logistic regression. A had no numeric branch. A-LR-R1 used eight encoded columns, an intercept, L2 regularization, C = .1, no class weights and L-BFGS with tolerance .0001 and a 2,000-iteration limit. It converged in 17 iterations. The model card gives the exact inclusive cutoff.
4. Each full search evaluated ten settings over five folds grouped by lender and refitted one model per family. Among family winners within one standard error of the highest mean denial AP, the preference order was logistic regression, random forest, then XGBoost. The search did not combine fairness and accuracy into one objective. The validation sample could share lenders with training.
5. Each selected global cutoff maximized validation balanced accuracy. Ties favored higher denial recall, proximity to .50 and then the lower cutoff. Validation informed selection, so the findings are exploratory. Unless a comparison specifies common scores or a common rule, each model uses its own historical cutoff. M5 changed labels only. Changing a cutoff leaves the probability metrics unchanged.

## How to read the metrics

| Quantity | Definition | Frequent misinterpretation |
|---|---|---|
| Denial AP | Sum of precision times recall increment using one minus the historical-positive probability. Denial prevalence provides a reference. | Comparing AP across different class mixtures can misattribute cohort effects to refitting. |
| ROC AUC | Share of correctly ordered positive–denial pairs, with half credit for ties. | Overall AUC alone cannot establish within-lender ranking or useful segment cutoffs. |
| Within-lender AUC | Count correctly ordered pairs plus half the ties within each lender. Sum across lenders and divide by all eligible same-lender pairs. | Lenders with more eligible pairs carry more weight than they would in an equal-weight average. |
| Brier and log loss | Mean squared error and mean negative log probability of the observed label. Lower is better. | Better overall loss cannot establish conditional calibration. |
| Balanced accuracy | Mean of positive recall and denial recall. | Same aggregate value can hide different reallocations of errors. |
| Selection | Fraction of applications that the model classifies as positive. | A positive classification is a model output. It cannot establish that a lender granted credit. |
| FPR and FNR | Positive classification among denials and negative classification among historical positives, respectively. | A discrepancy with a historical label does not prove that an actual decision harmed someone. |

## Support and uncertainty

A gap subtracts the reference rate from the named group’s rate. A ratio divides the former by the latter. The references are White, Male, Not Hispanic or Latino and age 25–34. The displayed exploratory intersection uses White male as the reference. Joint and unavailable categories stay separate. The figures show a selection of supported comparisons.

Support requires at least 100 observations and 20 relevant lenders on both sides. For conditional errors the conditioning outcome must have at least 30 records. Ten decisions in each direction are required in the relevant denominator. Calibration requires 30 of each outcome. Disclosure suppression applies below 30 overall or five in either outcome, including complementary suppression. A uniform prediction segment can be shown descriptively at large aggregate support while remaining ineligible for comparative inference.

The A-LR-R1 intervals resample whole lenders 2,000 times using seed 20261228. Paired contrasts use the same weights for a lender on common applications. Each marginal percentile interval required at least 1,800 finite draws. The largest lender share and the reciprocal of the sum of squared shares measure concentration. Severe concentration limits interpretation to descriptive results. An absolute gap of five percentage points or a selection ratio below .80 prompts review. Intervals omit model and cutoff selection uncertainty and provide no simultaneous guarantee across comparisons.

The planned family of 68 comparisons was based on **training support**. No confirmatory test took place. The retained records lack individual reasons for excluding 20 of 88 possible comparisons. The 62 supported main contrasts at the validation rule form a different set. With 2,000 draws the proposed Holm correction could have limited resolution. H5 remains untested.

## Sensitivity, interpretation and governance

- E3 held the logistic design fixed across three LTV representations. E4 examined the original scores on actions 1 and 3 before comparing refits on the same applications. E5 restricted the sample to conventional loans and dropped loan type because it was constant. Agreement on ordering does not prove equal original probabilities.
- Interventional SHAP used training samples as a reference for the forest’s predicted probabilities. Permutation measured the change in AP after shuffling a field either globally or within lenders. Both methods can disrupt relationships among fields. Neither establishes what a lender knew at decision time.
- Synthetic scenarios varied eligible inputs only. The DTI edits compare a one-point move with replacement by an unavailable category. Joint edits remove valuation and LTV together. Scenario denominators differ. Their effects cannot be summed or interpreted as empirical outage rates.
- M1–M5 were compared with a fixed diagnostic forest under 34 criteria. Each needed its own targeted benefit and applicable shared requirements. The shared stress test considered excess widening in absolute subgroup gaps versus baseline behavior under the same joint loss, with limits of one percentage point for main groups and two for intersections. All five exceeded a limit. No change to those rules followed.
- The original logistic model was lost and reconstructed once. No model was frozen for a final evaluation. The 2025 holdout remains reserved. Closing the research did not resolve the remaining risks.

## Software boundary

The dashboard runs locally with inline JavaScript, CSS and aggregate JSON. It has no scoring service, file upload, record search or persistent storage. A content security policy binds the script to its checksum. Fonts can vary by device. Use the PDF for the fixed slide layout and the PowerPoint file for editable slides. No model software is needed to explore the results.
