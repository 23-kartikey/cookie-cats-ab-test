# Cookie Cats A/B Test Results

## Data quality

- Rows loaded: 90,189
- Duplicate user IDs: 0
- Missing values in required columns: 0
- Rows remaining after cleaning: 90,189
- Gate 30 players: 44,700
- Gate 40 players: 45,489
- Sample ratio check p-value: 0.0086
- Median game rounds: 16
- Maximum game rounds: 49,854

## Retention results

Positive differences favor gate 30.

| Metric | Gate 30 | Gate 40 | Difference (pp) | 95% CI (pp) | p-value |
|---|---:|---:|---:|---:|---:|
| 1-day | 44.82% | 44.23% | 0.59 | -0.06 to 1.24 | 0.0744 |
| 7-day | 19.02% | 18.20% | 0.82 | 0.31 to 1.33 | 0.0016 |

## Recommendation

**Do not move the gate. Gate 30 has higher 7-day retention.**

## Sample ratio check

The sample ratio check returned a p-value of 0.0086.
The group sizes differ more than expected under a 50/50 allocation. Investigate the assignment process before relying on the experiment.

## Visualization

![Retention comparison](retention_comparison.png)

## Limitations

- The dataset measures retention and game rounds, not revenue.
- Player characteristics such as country and device are unavailable.
- Two retention metrics are tested without a multiple-comparison correction.
- The confidence intervals use a normal approximation.
- A sample ratio issue, if present, should be investigated before making a final product decision.
