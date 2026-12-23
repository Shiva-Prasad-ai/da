import pandas as pd
from scipy.stats import ttest_ind, t

df = pd.read_csv("Luggage.csv")

wing_a = df[df["wing"] == "A"]["delivery_time_minutes"]
wing_b = df[df["wing"] == "B"]["delivery_time_minutes"]

alpha = 0.05

n1 = len(wing_a)
n2 = len(wing_b)

df_value = n1 + n2 - 2

t_value, p_value = ttest_ind(wing_a, wing_b, equal_var=True)

critical_t = t.ppf(1 - alpha / 2, df_value)

print("Mean Wing A:", round(wing_a.mean(), 2))
print("Mean Wing B:", round(wing_b.mean(), 2))
print("Degrees of freedom:", df_value)
print("Calculated t-value:", round(t_value, 4))
print("Critical t-value:", round(critical_t, 4))

if abs(t_value) > critical_t:
    print("Decision: Reject H0")
    print("Conclusion: The mean delivery times are significantly different.")
else:
    print("Decision: Fail to reject H0")
    print("Conclusion: There is no significant difference in mean delivery times.")
