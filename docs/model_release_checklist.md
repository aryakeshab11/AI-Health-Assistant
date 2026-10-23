# Model Release Checklist

## Purpose
This checklist ensures that no model or release is approved without proper validation, safety review, and rollback planning.

## Release gates

### 1. Data quality gate
- dataset schema reviewed
- missing values checked
- label distribution reviewed
- duplicates removed
- language tags verified
- urgent/safety cases reviewed

### 2. Train/validation/test gate
- train split created
- validation split created
- test split created
- stratification used when relevant
- no leakage between splits

### 3. Model comparison gate
- baseline model run
- classical model run
- deep learning model review if needed
- multilingual model review if needed
- results recorded in report

### 4. Metrics gate
Confirm the following metrics are reviewed:
- accuracy
- precision
- recall
- F1-score
- macro F1
- confusion matrix
- safety false negative rate
- latency
- model size

### 5. Safety gate
- urgent symptom cases evaluated
- safety triage recall is acceptable
- no unsafe treatment language in output
- route logic tested on edge cases

### 6. Multilingual gate
- English samples checked
- Nepali/Hindi samples checked if supported
- language detection and normalization tested
- translation/ASR issues assessed if voice is enabled

### 7. Rollback gate
- previous model version known
- rollback plan documented
- emergency disable path confirmed
- release notes prepared

### 8. Approval gate
A release is approved only if:
- model validation report is reviewed
- risk policy reviewed
- incident response plan reviewed
- product owner approves
- engineering lead approves
- safety reviewer approves if health risk is involved

## Approval record
Record the following:
- model name
- version
- dataset version
- validation report path
- reviewer names
- date approved
- release reason

## Do not proceed when
- safety triage recall is weak
- urgent symptom cases fail
- model quality is unstable across validation/test splits
- the dataset is poorly labeled or unbalanced without mitigation
- the rollback path is unclear

## Final rule
No model can be promoted to production if the team cannot explain the metrics, the risk, and the rollback path.
