import pandas as pd
from scipy.stats import ttest_rel

df = pd.read_csv("Concrete.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

n = len(df)
print("\nTotal Number of Samples =", n)

strength_2_days = df["2_days"]
strength_7_days = df["7_days"]

mean_2_days = strength_2_days.mean()
mean_7_days = strength_7_days.mean()
print("\nMean Strength at 2 Days =", mean_2_days)
print("Mean Strength at 7 Days =", mean_7_days)

t_statistic, p_value = ttest_rel(
    strength_2_days,
    strength_7_days,
    alternative="less"
)
alpha = 0.01

print("\nPaired t-Test Results")
print("t-statistic =", t_statistic)
print("p-value =", p_value)
print("\nLevel of Significance =", alpha)

if p_value < alpha:
    print("\nReject the Null Hypothesis")
    print("Conclusion: There is sufficient evidence that")
    print("the mean concrete strength at 2 days is lower")
    print("than the mean concrete strength at 7 days.")
else:
    print("\nFail to Reject the Null Hypothesis")
    print("Conclusion: There is not sufficient evidence that")
    print("the mean concrete strength at 2 days is lower")
    print("than the mean concrete strength at 7 days.")
