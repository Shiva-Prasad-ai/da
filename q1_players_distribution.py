import pandas as pd

df = pd.read_csv("players_info.csv")

print("First Five Records")
print(df.head())

print("\nColumn Names")
print(df.columns)

total_players = len(df)
print("\nTotal Number of Players =", total_players)

print("\na) Probability Distribution of Gender")
gender_frequency = df["gender"].value_counts()
gender_probability = gender_frequency / total_players
gender_result = pd.DataFrame({
    "Frequency": gender_frequency,
    "Probability": gender_probability,
    "Percentage": gender_probability * 100
})
print(gender_result)
print("\nTotal Probability =", gender_probability.sum())

print("\nb) Probability Distribution of Batting Style")
batting_frequency = df["batting_style"].value_counts()
batting_probability = batting_frequency / total_players
batting_result = pd.DataFrame({
    "Frequency": batting_frequency,
    "Probability": batting_probability,
    "Percentage": batting_probability * 100
})
print(batting_result)
print("\nTotal Probability =", batting_probability.sum())

print("\nc) Probability Distribution of Bowling Style")
bowling_frequency = df["bowling_style"].value_counts()
bowling_probability = bowling_frequency / total_players
bowling_result = pd.DataFrame({
    "Frequency": bowling_frequency,
    "Probability": bowling_probability,
    "Percentage": bowling_probability * 100
})
print(bowling_result)
print("\nTotal Probability =", bowling_probability.sum())

print("\nd) Probability Distribution of Player Position")
position_frequency = df["position"].value_counts()
position_probability = position_frequency / total_players
position_result = pd.DataFrame({
    "Frequency": position_frequency,
    "Probability": position_probability,
    "Percentage": position_probability * 100
})
print(position_result)
print("\nTotal Probability =", position_probability.sum())

print("\ne) Probability Distribution of Country")
country_frequency = df["country"].value_counts()
country_probability = country_frequency / total_players
country_result = pd.DataFrame({
    "Frequency": country_frequency,
    "Probability": country_probability,
    "Percentage": country_probability * 100
})
print(country_result)
print("\nTotal Probability =", country_probability.sum())
