import pandas as pd
from scipy.stats import ttest_ind

df = pd.read_csv("Luggage.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

wing_a = df[df["Wing"] == "A"]["DeliveryTime"]
wing_b = df[df["Wing"] == "B"]["DeliveryTime"]

n_a = len(wing_a)
n_b = len(wing_b)
print("\nNumber of deliveries in Wing A =", n_a)
print("Number of deliveries in Wing B =", n_b)

mean_a = wing_a.mean()
mean_b = wing_b.mean()
print("\nMean Delivery Time - Wing A =", mean_a)
print("Mean Delivery Time - Wing B =", mean_b)

t_statistic, p_value = ttest_ind(wing_a, wing_b)
alpha = 0.05

print("\nIndependent Two-Sample t-Test Results")
print("t-statistic =", t_statistic)
print("p-value =", p_value)
print("\nLevel of Significance =", alpha)

if p_value < alpha:
    print("\nReject the Null Hypothesis")
    print("Conclusion: There is a significant difference")
    print("between the mean delivery times of Wing A and Wing B.")
else:
    print("\nFail to Reject the Null Hypothesis")
    print("Conclusion: There is no significant difference")
    print("between the mean delivery times of Wing A and Wing B.")
