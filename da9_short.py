import pandas as pd

df = pd.read_csv("laptops.csv")

numeric_cols = df.select_dtypes(include="number").columns
corr_matrix = df[numeric_cols].corr()

price_corr = corr_matrix["price"].sort_values(ascending=False)

print("Correlation Matrix:")
print(corr_matrix.round(3))

print("\nCorrelation with Laptop Price:")
print(price_corr.round(4))

other_factors = price_corr.drop("price")
strongest = other_factors.abs().idxmax()

print("\nStrongest Relationship with Price:")
print(strongest, "=", round(other_factors[strongest], 4))
