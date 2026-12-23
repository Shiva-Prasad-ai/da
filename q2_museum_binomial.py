from math import comb
import pandas as pd
import matplotlib.pyplot as plt

n = 10
p = 0.80
q = 1 - p

x = 10
prob_everyone = comb(n, x) * (p ** x) * (q ** (n - x))

print("PART 1: Every visitor buys a souvenir")
print("Probability that every visitor buys a souvenir =", prob_everyone)
print("Percentage =", prob_everyone * 100)

prob_max_7 = 0
probability_values = []

for x in range(n + 1):
    probability = comb(n, x) * (p ** x) * (q ** (n - x))
    probability_values.append(probability)
    if x <= 7:
        prob_max_7 += probability

print("\nPART 2: At most 7 visitors buy souvenirs")
print("Probability that at most 7 visitors buy =", prob_max_7)
print("Percentage =", prob_max_7 * 100)

distribution = pd.DataFrame({
    "Visitors Buying": range(n + 1),
    "Probability": probability_values
})

print("\nComplete Probability Distribution")
print(distribution)
print("\nTotal Probability =", sum(probability_values))

print("\nFINAL ANSWERS")
print("P(X = 10) =", round(prob_everyone, 4))
print("P(X <= 7) =", round(prob_max_7, 4))

plt.figure(figsize=(8, 5))
plt.bar(range(n + 1), probability_values)
plt.xlabel("Number of Visitors Buying Souvenirs")
plt.ylabel("Probability")
plt.title("Binomial Probability Distribution")
plt.xticks(range(n + 1))
plt.grid(axis="y")
plt.show()
