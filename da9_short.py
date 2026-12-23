import pandas as pd
from sklearn.linear_model import LinearRegression

df = pd.read_csv("laptops_1.csv")

X = df.drop(columns=["laptop_id", "price_inr"])
y = df["price_inr"]

X = pd.get_dummies(X, columns=["brand", "processor"], drop_first=True)

model = LinearRegression()
model.fit(X, y)

predicted_price = model.predict(X)

result = pd.DataFrame({
    "Actual_Price": y.head(10),
    "Predicted_Price": predicted_price[:10].round(2)
})

print("First 10 Actual and Predicted Laptop Prices")
print(result)
