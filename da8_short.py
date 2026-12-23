import pandas as pd
from scipy.stats import chi2_contingency, chi2

data = {
    "Promoted": [15, 16],
    "Not_Promoted": [9, 15]
}

companies = ["A", "B"]

table = pd.DataFrame(data, index=companies)

chi_square, dof, expected = chi2_contingency(table, correction=False)

alpha = 0.05

critical_value = chi2.ppf(1 - alpha, dof)

print("Observed Frequencies:")
print(table)

print("\nExpected Frequencies:")
print(expected.round(2))

print("\nDegrees of freedom:", dof)
print("Calculated Chi-Square:", round(chi_square, 4))
print("Critical Chi-Square:", round(critical_value, 4))

if chi_square > critical_value:
    print("Decision: Reject H0")
    print("Conclusion: Promotion status is associated with company origin.")
else:
    print("Decision: Fail to reject H0")
    print("Conclusion: No significant association exists between promotion status and company origin.")
