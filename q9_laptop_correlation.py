import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("laptops.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

total_observations = len(df)
print("\nTotal Number of Observations =", total_observations)

numeric_columns = df.select_dtypes(include="number").columns
print("\nNumerical Columns")
print(numeric_columns)

correlation_matrix = df[numeric_columns].corr()
print("\nCorrelation Matrix")
print(correlation_matrix)

price_correlation = correlation_matrix["Price"].sort_values(
    ascending=False
)
print("\nCorrelation with Laptop Price")
print(price_correlation)

print("\nFactors Related to Laptop Price")
for factor, correlation in price_correlation.items():
    print(factor, "=", round(correlation, 4))

other_factors = price_correlation.drop("Price")
strongest_factor = other_factors.abs().idxmax()
strongest_correlation = other_factors[strongest_factor]

print("\nStrongest Relationship with Price:")
print(strongest_factor, "=", round(strongest_correlation, 4))

plt.figure(figsize=(10, 6))
other_factors.sort_values().plot(kind="barh")
plt.xlabel("Correlation Coefficient")
plt.ylabel("Factors")
plt.title("Correlation of Laptop Price with Other Factors")
plt.show()
