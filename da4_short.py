import pandas as pd
import math
from scipy.stats import t

data = pd.read_csv("InternetMobileTime.csv")

sample = data["mobile_time_minutes"]

reference_mean = 144
alpha = 0.05

n = len(sample)
df = n - 1

sample_mean = sample.mean()
sample_std = sample.std()

t_value = (sample_mean - reference_mean) / (sample_std / math.sqrt(n))

critical_t = t.ppf(1 - alpha / 2, df)

print("Sample mean:", round(sample_mean, 2))
print("Sample standard deviation:", round(sample_std, 2))
print("Degrees of freedom =", df)
print("Calculated t-value:", round(t_value, 4))
print("Critical t-value:", round(critical_t, 4))

if abs(t_value) > critical_t:
    print("Decision: Reject H0")
    print("Conclusion: Mean mobile time differs significantly from 144 minutes.")
else:
    print("Decision: Fail to reject H0")
    print("Conclusion: No significant evidence that mean mobile time differs from 144 minutes.")
