import pandas as pd

df = pd.read_csv("players_info.csv")

fields = {
    "Gender": "Gender",
    "Batting Style": "Batting_Style",
    "Bowling Style": "Bowling_Style",
    "Player Position": "Position",
    "Country": "Country"
}

for title, column in fields.items():
    probability = df[column].value_counts(normalize=True).round(3)
    print(f"\n{title} Probability Distribution")
    print(probability)
