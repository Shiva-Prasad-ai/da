import pandas as pd
import math
from scipy.stats import t

df = pd.read_csv("Concrete.csv")

strength_2 = df["strength_2_days"]
strength_7 = df["strength_7_days"]

alpha = 0.01

n = len(df)
df_value = n - 1

difference = strength_2 - strength_7

mean_difference = difference.mean()
std_difference = difference.std()

t_value = mean_difference / (std_difference / math.sqrt(n))

critical_t = t.ppf(alpha, df_value)

print("Mean strength at 2 days:", round(strength_2.mean(), 3))
print("Mean strength at 7 days:", round(strength_7.mean(), 3))
print("Degrees of freedom:", df_value)
print("Calculated t-value:", round(t_value, 4))
print("Critical t-value:", round(critical_t, 4))

if t_value < critical_t:
    print("Decision: Reject H0")
    print("Conclusion: Mean strength at 2 days is significantly lower than at 7 days.")
else:
    print("Decision: Fail to reject H0")
    print("Conclusion: There is no significant evidence that 2-day strength is lower.")
