
"""Cookie Cats A/B test: impact of moving the first gate from level 30 to 40."""

import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chisquare, norm


# 1. Load and validate the dataset
df = pd.read_csv("cookie_cats.csv")

required_columns = [
    "userid",
    "version",
    "sum_gamerounds",
    "retention_1",
    "retention_7",
]

missing_columns = set(required_columns) - set(df.columns)
if missing_columns:
    raise ValueError(f"Dataset is missing columns: {sorted(missing_columns)}")

rows_loaded = len(df)
duplicate_users = df["userid"].duplicated().sum()
missing_values = df[required_columns].isna().sum().sum()

df = df.drop_duplicates("userid").dropna(subset=required_columns)

expected_groups = ["gate_30", "gate_40"]
unexpected_groups = set(df["version"].unique()) - set(expected_groups)

if unexpected_groups:
    raise ValueError(f"Unexpected experiment groups: {unexpected_groups}")

group_sizes = df["version"].value_counts().reindex(
    expected_groups, fill_value=0
)

if (group_sizes == 0).any():
    raise ValueError("Both experiment groups must contain players.")

# 2. Check sample ratio balance
balance_p_value = chisquare(group_sizes).pvalue


# 3. Compare retention using a two-proportion z-test
def compare_retention(column):
    grouped = df.groupby("version")[column]

    rates = grouped.mean().reindex(expected_groups)
    successes = grouped.sum().reindex(expected_groups)
    sample_sizes = grouped.count().reindex(expected_groups)

    # Positive difference means gate_30 has higher retention.
    difference = rates["gate_30"] - rates["gate_40"]

    pooled_rate = successes.sum() / sample_sizes.sum()

    standard_error_test = (
        pooled_rate
        * (1 - pooled_rate)
        * (1 / sample_sizes).sum()
    ) ** 0.5

    standard_error_ci = (
        rates * (1 - rates) / sample_sizes
    ).sum() ** 0.5

    z_score = difference / standard_error_test
    p_value = 2 * norm.sf(abs(z_score))

    ci_low = difference - 1.96 * standard_error_ci
    ci_high = difference + 1.96 * standard_error_ci

    return rates, difference, ci_low, ci_high, p_value


results = {
    "1-day": compare_retention("retention_1"),
    "7-day": compare_retention("retention_7"),
}


# 4. Make a retention comparison chart
metrics = ["1-day", "7-day"]
gate_30_rates = [results[m][0]["gate_30"] * 100 for m in metrics]
gate_40_rates = [results[m][0]["gate_40"] * 100 for m in metrics]

positions = range(len(metrics))
bar_width = 0.35

fig, ax = plt.subplots(figsize=(8, 5))

bars_30 = ax.bar(
    [p - bar_width / 2 for p in positions],
    gate_30_rates,
    bar_width,
    label="Gate 30 (Control)",
)

bars_40 = ax.bar(
    [p + bar_width / 2 for p in positions],
    gate_40_rates,
    bar_width,
    label="Gate 40 (Test)",
)

ax.set_title("Player Retention: Gate 30 vs Gate 40", pad=15)
ax.set_ylabel("Retention (%)")
ax.set_xticks(list(positions))
ax.set_xticklabels(metrics)
ax.set_ylim(0, max(gate_30_rates + gate_40_rates) * 1.2)
ax.legend()
ax.grid(axis="y", alpha=0.25)
ax.set_axisbelow(True)

ax.bar_label(bars_30, fmt="%.2f%%", padding=3)
ax.bar_label(bars_40, fmt="%.2f%%", padding=3)

fig.tight_layout()
fig.savefig("retention_comparison.png", dpi=200, bbox_inches="tight")
plt.close(fig)


# 5. Make a decision based on 7-day retention
_, _, ci_low, ci_high, _ = results["7-day"]

if ci_low > 0:
    decision = "Do not move the gate. Gate 30 has higher 7-day retention."
elif ci_high < 0:
    decision = "Move the gate to level 40. Gate 40 has higher 7-day retention."
else:
    decision = "No clear difference. More evidence may be needed."


# 6. Generate the results report
report = [
    "# Cookie Cats A/B Test Results",
    "",
    "## Data quality",
    "",
    f"- Rows loaded: {rows_loaded:,}",
    f"- Duplicate user IDs: {duplicate_users:,}",
    f"- Missing values in required columns: {missing_values:,}",
    f"- Rows remaining after cleaning: {len(df):,}",
    f"- Gate 30 players: {group_sizes['gate_30']:,}",
    f"- Gate 40 players: {group_sizes['gate_40']:,}",
    f"- Sample ratio check p-value: {balance_p_value:.4f}",
    f"- Median game rounds: {df['sum_gamerounds'].median():.0f}",
    f"- Maximum game rounds: {df['sum_gamerounds'].max():,}",
    "",
    "## Retention results",
    "",
    "Positive differences favor gate 30.",
    "",
    "| Metric | Gate 30 | Gate 40 | Difference (pp) | 95% CI (pp) | p-value |",
    "|---|---:|---:|---:|---:|---:|",
]

for metric, (rates, diff, low, high, p_value) in results.items():
    report.append(
        f"| {metric} | {rates['gate_30']:.2%} | "
        f"{rates['gate_40']:.2%} | {diff * 100:.2f} | "
        f"{low * 100:.2f} to {high * 100:.2f} | {p_value:.4f} |"
    )

report += [
    "",
    "## Recommendation",
    "",
    f"**{decision}**",
    "",
    "## Sample ratio check",
    "",
    f"The sample ratio check returned a p-value of {balance_p_value:.4f}.",
]

if balance_p_value < 0.05:
    report.append(
        "The group sizes differ more than expected under a 50/50 allocation. "
        "Investigate the assignment process before relying on the experiment."
    )
else:
    report.append(
        "The sample ratio check did not detect a significant departure "
        "from a 50/50 allocation."
    )

report += [
    "",
    "## Visualization",
    "",
    "![Retention comparison](retention_comparison.png)",
    "",
    "## Limitations",
    "",
    "- The dataset measures retention and game rounds, not revenue.",
    "- Player characteristics such as country and device are unavailable.",
    "- Two retention metrics are tested without a multiple-comparison correction.",
    "- The confidence intervals use a normal approximation.",
    "- A sample ratio issue, if present, should be investigated before making "
    "a final product decision.",
    "",
]

report_text = "\n".join(report)

with open("results.md", "w", encoding="utf-8") as file:
    file.write(report_text)

print(report_text)
print("\nChart saved as retention_comparison.png")
