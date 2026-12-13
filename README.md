# Cookie Cats A/B Test Analysis

An A/B testing analysis of the mobile puzzle game Cookie Cats, investigating whether moving the first progression gate from level 30 to level 40 affects player retention.

## Business Question

Does moving the first gate from level 30 to level 40 improve player retention?

- **Control group:** Gate at level 30 (`gate_30`)
- **Treatment group:** Gate at level 40 (`gate_40`)

## Dataset

The analysis uses the Cookie Cats mobile games A/B testing dataset from Kaggle.

The dataset is not included in this repository. Place `cookie_cats.csv` in the project root before running the analysis.

| Column | Description |
|---|---|
| `userid` | Unique player identifier |
| `version` | Experiment group (`gate_30` or `gate_40`) |
| `sum_gamerounds` | Number of game rounds played |
| `retention_1` | Whether the player returned after one day |
| `retention_7` | Whether the player returned after seven days |

## Methodology

1. Inspect the dataset for missing values and duplicate player IDs.
2. Compare experiment group sizes using a chi-square goodness-of-fit test.
3. Calculate one-day and seven-day retention rates.
4. Compare retention using two-proportion z-tests.
5. Calculate 95% confidence intervals for retention differences.
6. Interpret the results and document limitations.

## Key Findings

The dataset contains **90,189 players**.

| Metric | Gate 30 | Gate 40 | Difference |
|---|---:|---:|---:|
| 1-day retention | 44.82% | 44.23% | +0.59 pp |
| 7-day retention | 19.02% | 18.20% | +0.82 pp |

The seven-day retention difference favors Gate 30:

- Difference: **+0.82 percentage points**
- 95% confidence interval: **+0.31 to +1.33 percentage points**
- p-value: **0.0016**

The one-day retention difference is not statistically significant at the 5% level.

## Retention Visualization

![Retention comparison](retention_comparison.png)

## Important Experiment Quality Check

The sample ratio check returned a p-value of **0.0086**.

The observed group sizes differ more than expected under an assumed 50/50 allocation. This potential sample ratio mismatch should be investigated before making a final product decision.

Although the seven-day retention results favor Gate 30, the allocation issue means the findings should be interpreted with caution.

## Limitations

- The dataset measures retention and game rounds, not revenue.
- Player attributes such as country and device are unavailable.
- Two retention metrics are tested without a multiple-comparison correction.
- Confidence intervals use a normal approximation.
- The sample ratio mismatch requires further investigation.

## How to Run

Clone the repository and install dependencies:

```bash
pip install -r requirements.txt
```

Place `cookie_cats.csv` in the project root, then run:

```bash
python analysis.py
```

The script generates:

- `results.md` — detailed analysis results.
- `retention_comparison.png` — retention comparison chart.

## Project Structure

```text
cookie-cats-ab-test/
├── analysis.py
├── README.md
├── requirements.txt
├── results.md
├── retention_comparison.png
└── .gitignore
```