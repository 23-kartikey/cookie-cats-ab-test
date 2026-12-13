# Cookie Cats A/B Test Analysis

Cookie Cats is a mobile puzzle game. This project tests whether moving its first gate from level 30 to level 40 changes player retention.

## Data
`cookie_cats.csv` from Kaggle (search "Mobile Games A/B Testing Cookie Cats"). The file is not committed here.

| Column | Meaning |
|---|---|
| userid | Player ID |
| version | gate_30 (control) or gate_40 (test) |
| sum_gamerounds | Rounds played in the first 14 days |
| retention_1 | Returned 1 day after installing |
| retention_7 | Returned 7 days after installing |

## Method
1. Check for duplicates and missing values.
2. Check group balance with a chi-square test.
3. Compare 1-day and 7-day retention with two-proportion z-tests and 95% confidence intervals.
4. Decide using 7-day retention.

## Run
```
pip install -r requirements.txt
python analysis.py
```
Put `cookie_cats.csv` in this folder first. Results are printed and saved to [results.md](results.md).

## Limitations
- The data covers retention and rounds played, not revenue.
- There is no player information (country, device), so segments cannot be compared.
- Two retention metrics are tested without a multiple-comparison correction.
