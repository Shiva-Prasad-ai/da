import pandas as pd
from scipy.stats import ttest_1samp

df = pd.read_csv("InternetMobileTime.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

n = len(df)
print("\nTotal Number of Observations =", n)

sample_mean = df["MobileTime"].mean()
print("\nSample Mean =", sample_mean)

population_mean = 144
t_statistic, p_value = ttest_1samp(
    df["MobileTime"],
    population_mean
)

print("\nOne-Sample t-Test Results")
print("t-statistic =", t_statistic)
print("p-value =", p_value)

alpha = 0.05
print("\nLevel of Significance =", alpha)

if p_value < alpha:
    print("\nReject the Null Hypothesis")
    print("Conclusion: There is sufficient evidence that")
    print("the population mean mobile Internet usage time")
    print("is different from 144 minutes.")
else:
    print("\nFail to Reject the Null Hypothesis")
    print("Conclusion: There is not sufficient evidence that")
    print("the population mean mobile Internet usage time")
    print("is different from 144 minutes.")
