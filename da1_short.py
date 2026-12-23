import pandas as pd

df = pd.read_csv("players_info.csv")

fields = {
    "Gender": "gender",
    "Batting Style": "batting_style",
    "Bowling Style": "bowling_style",
    "Player Position": "position",
    "Country": "country"
}

for title, column in fields.items():
    probability = df[column].value_counts(normalize=True).round(3)
    print(f"\n{title} Probability Distribution")
    print(probability)
