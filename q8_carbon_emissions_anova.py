import pandas as pd
from scipy.stats import f_oneway

df = pd.read_csv("AOVData.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

total_observations = len(df)
print("\nTotal Number of Observations =", total_observations)

print("\nFuel Types")
print(df["FuelType"].unique())

print("\nMean Carbon Emission for Each Fuel Type")
mean_values = df.groupby("FuelType")["CarbonEmission"].mean()
print(mean_values)

petrol = df[df["FuelType"] == "Petrol"]["CarbonEmission"]
diesel = df[df["FuelType"] == "Diesel"]["CarbonEmission"]
hybrid = df[df["FuelType"] == "Hybrid"]["CarbonEmission"]
electric = df[df["FuelType"] == "Electric"]["CarbonEmission"]

f_statistic, p_value = f_oneway(
    petrol,
    diesel,
    hybrid,
    electric
)
alpha = 0.05

print("\nOne-Way ANOVA Results")
print("F-statistic =", f_statistic)
print("p-value =", p_value)
print("\nLevel of Significance =", alpha)

if p_value < alpha:
    print("\nReject the Null Hypothesis")
    print("Conclusion: There is sufficient evidence")
    print("that mean carbon emissions differ")
    print("according to fuel type.")
else:
    print("\nFail to Reject the Null Hypothesis")
    print("Conclusion: There is not sufficient evidence")
    print("that mean carbon emissions differ")
    print("according to fuel type.")
