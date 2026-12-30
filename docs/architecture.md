# Architecture notes

## Pipeline

```mermaid
flowchart LR
    D[(Dataset<br/>4,424 students)] --> F[Feature engineering<br/>10 discrete features]
    F --> S[Stratified 70/30 split]
    S --> M1[Naive Bayes]
    S --> M2[Semi-naive Bayes<br/>joint semester tables]
    S --> M3[TAN network]
    S --> M4[Logistic Regression]
    M1 & M2 & M3 & M4 --> E[Evaluation<br/>accuracy, F1, log loss, AUC]
    M2 --> J[model/prior_model.json]
    J --> B[scripts/build_site.py]
    B --> W[web/<br/>landing page and app]
    W --> P[GitHub Pages]
```

## The deployed model

Prior uses a semi-naive Bayes classifier. Each outcome `C` has a prior `P(C)`. Answers are grouped
into independent units: six single features and two joint tables, one per semester.

```
P(C | answers)  is proportional to  P(C) x P(Sem 1 coursework, Sem 1 grade | C)
                                         x P(Sem 2 coursework, Sem 2 grade | C)
                                         x P(tuition | C) x P(scholarship | C) x ...
```

Unanswered questions are skipped. For a half-answered group, the missing member is summed out of the
joint table, so the result is the exact marginal rather than a guess.

## Decisions

| Decision | Reason |
|---|---|
| Discrete features | Every probability becomes a readable table of counts. |
| Joint semester tables | Coursework and grade of one semester are almost duplicates. Counting them separately made probabilities overconfident (log loss 0.851 against 0.702). |
| No Course feature | The 17 programs belong to one Portuguese institution and cannot be mapped to other universities. |
| CGPA x 5 conversion | HEC baseline: percentage = CGPA x 25, and the dataset grade is percentage / 5. NUTECH publishes no official formula. |
| Static site | The tables ship inside the page, so there is no server, no account and no data leaves the browser. |
| Escaped user input | The visitor's name is HTML-escaped before it is rendered (see `tests/test_escape.py`). |

## Where things live

| Path | Purpose |
|---|---|
| `notebooks/bayesian_analysis.ipynb` | Training, evaluation and export of `prior_model.json` |
| `src/index.template.html` | App source with `__LOGO__` and `__MODEL__` placeholders |
| `src/landing.html` | Landing page source |
| `scripts/build_site.py` | Builds `web/` from the sources and the model |
| `tests/` | Integrity and security checks run by CI |
