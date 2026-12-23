import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("sat_score.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

total_students = len(df)
print("\nTotal Students =", total_students)

less_800 = len(df[df["SAT_score"] < 800])
more_1300 = len(df[df["SAT_score"] > 1300])

prob_less_800 = less_800 / total_students
prob_more_1300 = more_1300 / total_students

print("\nStudents scoring below 800 =", less_800)
print("Probability =", prob_less_800)
print("Percentage =", prob_less_800 * 100)

print("\nStudents scoring above 1300 =", more_1300)
print("Probability =", prob_more_1300)
print("Percentage =", prob_more_1300 * 100)

plt.figure(figsize=(8, 5))
plt.hist(df["SAT_score"], bins=20)
plt.title("Distribution of SAT Scores")
plt.xlabel("SAT Score")
plt.ylabel("Number of Students")
plt.grid(True)
plt.show()
