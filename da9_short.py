import pandas as pd
from scipy.stats import f_oneway, f

df = pd.read_csv("AOVData.csv")

petrol = df[df["fuel_type"] == "Petrol"]["carbon_emission_gkm"]
diesel = df[df["fuel_type"] == "Diesel"]["carbon_emission_gkm"]
cng = df[df["fuel_type"] == "CNG"]["carbon_emission_gkm"]

alpha = 0.05

f_value, p_value = f_oneway(petrol, diesel, cng)

k = 3
n = len(df)

df_between = k - 1
df_within = n - k

critical_f = f.ppf(1 - alpha, df_between, df_within)

print("Mean Petrol:", round(petrol.mean(), 2))
print("Mean Diesel:", round(diesel.mean(), 2))
print("Mean CNG:", round(cng.mean(), 2))
print("Degrees of freedom between:", df_between)
print("Degrees of freedom within:", df_within)
print("Calculated F-value:", round(f_value, 4))
print("Critical F-value:", round(critical_f, 4))

if f_value > critical_f:
    print("Decision: Reject H0")
    print("Conclusion: Mean carbon emission differs significantly across fuel types.")
else:
    print("Decision: Fail to reject H0")
    print("Conclusion: No significant difference exists in mean carbon emission across fuel types.")
