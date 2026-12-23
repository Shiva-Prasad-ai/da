import pandas as pd
from scipy.stats import chi2_contingency

df = pd.read_csv("Promotions.csv")

print("Promotion Data")
print(df)

observed = [
    [15, 9],
    [16, 15]
]

chi_square, p_value, degrees_of_freedom, expected = chi2_contingency(
    observed,
    correction=False
)

print("\nExpected Frequencies")
print(expected)

print("\nChi-Square Test Results")
print("Chi-Square Statistic =", chi_square)
print("Degrees of Freedom =", degrees_of_freedom)
print("p-value =", p_value)

alpha = 0.05
print("\nLevel of Significance =", alpha)

if p_value < alpha:
    print("\nReject the Null Hypothesis")
    print("Conclusion: There is a significant association")
    print("between company and promotion status.")
    print("The allegation of favouritism is supported.")
else:
    print("\nFail to Reject the Null Hypothesis")
    print("Conclusion: There is no significant association")
    print("between company and promotion status.")
    print("The allegation of favouritism is not supported.")
