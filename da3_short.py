import pandas as pd

data = pd.read_csv("sat_score.csv")

total_students = len(data)

below_800 = (data["sat_score"] < 800).sum()
above_1300 = (data["sat_score"] > 1300).sum()

p_below_800 = below_800 / total_students
p_above_1300 = above_1300 / total_students

print("Total students:", total_students)
print("Students below 800:", below_800)
print("Probability below 800:", round(p_below_800, 4))
print("Students above 1300:", above_1300)
print("Probability above 1300:", round(p_above_1300, 4))
