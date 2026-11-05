# Disease-Specific Feature Engineering: Plan and Validation Gate

## Current implementation findings

The existing model training code performs text normalization and TF-IDF unigram/bigram extraction. The application agent modules reviewed are deterministic wellness-response builders and routing/safety keyword logic; repository evidence does not establish that Tuna, Muna, and Suna are separately deployed trained models. The checked-in training script uses labels including `tuna`, `muna`, and `suna`, while the app routes diabetes and heart health. The intended mapping for Muna must be confirmed before developing agent-specific feature sets.

## Safe implementation delivered

- `backend/ml/feature_engineering.py` is an experimental, opt-in feature-construction scaffold. It supports age in years and age-band indices only when externally reviewed cutpoints are explicitly provided; numeric lab observations only when test name and unit are explicitly allowlisted; and symptom indicators/combinations only when explicitly configured.
- `backend/ml/feature_schema.py` provides proposed Tuna/diabetes and Suna/heart-health candidate fields, lab-unit allowlists, and symptom vocabularies. Both schemas are explicitly marked `proposed_not_clinically_approved`; they contain no clinical value ranges, age cutpoints, symptom combinations, score thresholds, or care rules.
- `tests/test_feature_engineering.py` checks input validation, unit-symbol preservation, and that agent schemas remain unapproved and do not encode thresholds.

The helper does not apply clinical reference intervals, classify a lab as normal/abnormal, infer a diagnosis, calculate a risk score, recommend treatment, or perform triage. It is not integrated into model training or runtime agent responses. Muna remains omitted until product ownership confirms the intended domain.

## Candidate schemas (for review, not approved for use)

| Agent | Candidate domain | Candidate structured inputs | Current approval |
| --- | --- | --- | --- |
| Tuna | Diabetes | Age in years; HbA1c, fasting glucose, random glucose with explicit units; allowlisted symptom indicators | Not clinically approved; no cutpoints, normal/abnormal logic, or symptom interactions |
| Suna | Heart health | Age in years; HDL, LDL, triglycerides with explicit units; allowlisted symptom indicators | Not clinically approved; no cutpoints, normal/abnormal logic, or symptom interactions |
| Muna | Unconfirmed | None | Excluded until domain and app mapping are confirmed |

These are candidate field names for design review, not a recommendation to collect every item. The data owner and clinician must decide whether each field is necessary, lawful, appropriate for the intended population, and supported by a documented source. No clinical value ranges are set in code; engineering type/format bounds must not be confused with medical reference ranges.

## Required clinical and technical validation before use

For each agent and feature, create an approved specification that records:

1. Intended purpose, intended users, care context, and explicit non-purpose/limitations.
2. Target population, exclusions, language, age scope, care setting, and representative use conditions.
3. Feature definition, input format, canonical units, permitted source, missingness behavior, data-quality checks, and transformations.
4. Scientific/clinical provenance for any laboratory reference interval, age boundary, symptom combination, or published score. Cite current authoritative sources and confirm licensing/permission where relevant; do not copy thresholds into code until reviewed.
5. Clinical owner approval and intended-use/safety review, including whether the function could constitute regulated clinical decision support or a medical device in relevant jurisdictions.
6. Dataset provenance, consent/usage rights, label quality, leakage analysis, subgroup representation, and privacy protections.
7. A pre-registered evaluation plan with independent train/validation/test separation, external validation where feasible, calibration, sensitivity/specificity and predictive values at the intended prevalence, confidence intervals, subgroup performance, missing/out-of-range behavior, and comparison against a baseline.
8. Human-factors review, false-positive/false-negative harms, safety escalation, fallback behavior, monitoring, versioning, rollback, and post-deployment change control.

## Risk scores

No score has been selected or implemented. A score must not be described as "validated" merely because it is published or coded. Before considering one, the clinical owner must confirm intended population and setting, source/version and permitted use, input definitions, exclusions, calibration and performance in the target population, limitations, and whether local recalibration or prospective evaluation is needed. Do not generate patient risk classifications until that review and approval is complete.

## Acceptance gates

- **Gate 0 — Product mapping:** confirm Tuna/Muna/Suna domains and whether these are actually deployed models or conversational agent labels.
- **Gate 1 — Clinical specification:** clinicians approve feature definitions, value units, age boundaries, symptom combinations, and any score with source/version references.
- **Gate 2 — Data and implementation:** data owner approves dataset/use; transformations are deterministic, unit-aware, tested, versioned, and do not silently impute or reinterpret clinical values.
- **Gate 3 — Independent validation:** evaluation meets pre-agreed clinical and technical criteria on representative, leakage-controlled data; limitations are documented.
- **Gate 4 — Safety/regulatory/privacy review:** approve intended use, human oversight, privacy, security, and applicable regulatory analysis.
- **Gate 5 — Release approval:** only then consider integration into a model or agent, with monitoring, rollback, and change control.

## Test status and limitations

The added unit tests verify code-level input validation only. They are not clinical validation, do not establish safe ranges or useful predictive performance, and do not support diagnosis or treatment. Run `python -m unittest tests.test_feature_engineering` from the repository root in the project environment before merge/release; this remote repository edit has not executed the tests.
