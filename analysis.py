"""Cookie Cats A/B test: does moving the first gate from level 30 to 40 change retention?"""
import pandas as pd
from scipy.stats import chisquare, norm

# 1. Load and check the data
df = pd.read_csv("cookie_cats.csv")
rows = len(df)
duplicates = df["userid"].duplicated().sum()
missing = df.isna().sum().sum()
df = df.drop_duplicates("userid").dropna()

# 2. Group balance (sample ratio mismatch check against a 50/50 split)
sizes = df["version"].value_counts().sort_index()
srm_p = chisquare(sizes).pvalue


# 3. Two-proportion z-test with a 95% confidence interval
def compare(column):
    group = df.groupby("version")[column]
    rate, success, n = group.mean(), group.sum(), group.count()
    diff = rate["gate_30"] - rate["gate_40"]
    pooled = success.sum() / n.sum()
    se_test = (pooled * (1 - pooled) * (1 / n).sum()) ** 0.5  # pooled, for the p-value
    se_ci = (rate * (1 - rate) / n).sum() ** 0.5              # unpooled, for the interval
    p_value = 2 * norm.sf(abs(diff / se_test))
    return rate, diff, diff - 1.96 * se_ci, diff + 1.96 * se_ci, p_value


results = {"1-day": compare("retention_1"), "7-day": compare("retention_7")}

# 4. Decision, based on 7-day retention
_, _, low, high, _ = results["7-day"]
if low > 0:
    decision = "Do not ship. Keep the gate at level 30."
elif high < 0:
    decision = "Ship. Move the gate fto level 40."
else:
    decision = "Keep testing. The data does not show a clear difference."

# 5. Write the report
report = [
    "# Results",
    "",
    f"- Rows loaded: {rows:,}",
    f"- Duplicate user IDs: {duplicates}",
    f"- Missing values: {missing}",
    f"- Group sizes: gate_30 = {sizes['gate_30']:,}, gate_40 = {sizes['gate_40']:,}",
    f"- Group balance p-value: {srm_p:.4f}",
    f"- Game rounds per player: median {df['sum_gamerounds'].median():.0f}, max {df['sum_gamerounds'].max():,}",
    "",
    "| Retention | gate_30 | gate_40 | Difference (points) | 95% CI | p-value |",
    "|---|---|---|---|---|---|",
]
for name, (rate, diff, lo, hi, p) in results.items():
    report.append(
        f"| {name} | {rate['gate_30']:.2%} | {rate['gate_40']:.2%} | {diff * 100:.2f} "
        f"| {lo * 100:.2f} to {hi * 100:.2f} | {p:.4f} |"
    )
report += ["", f"**Decision:** {decision}", ""]
if srm_p < 0.05:
    report.append("**Caution:** the group sizes differ more than expected from a 50/50 split.")

text = "\n".join(report)
with open("results.md", "w") as f:
    f.write(text)
print(text)
