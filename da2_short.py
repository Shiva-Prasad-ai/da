from math import comb

n = 10
p = 0.8

p_all = p ** n

p_at_most_7 = sum(
    comb(n, k) * (p ** k) * ((1 - p) ** (n - k))
    for k in range(8)
)

print("Probability that all 10 buy:", round(p_all, 6))
print("Probability that at most 7 buy:", round(p_at_most_7, 6))
