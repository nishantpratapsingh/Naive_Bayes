import pandas as pd
import random

sports = [
    "India won the cricket match",
    "Football tournament starts tomorrow",
    "Olympic athletes prepare for finals",
    "The team secured a big victory",
    "Tennis championship attracts global players"
]

technology = [
    "New AI model released by tech company",
    "Cybersecurity threats are increasing",
    "Python remains popular in data science",
    "Cloud computing transforms businesses",
    "Researchers develop advanced robotics"
]

business = [
    "Stock market reaches new highs",
    "Company reports increased profits",
    "Startup secures major investment",
    "Inflation impacts global economy",
    "Business leaders discuss growth strategy"
]

politics = [
    "Government announces new policy",
    "Election campaigns continue nationwide",
    "Parliament passes important bill",
    "International leaders meet for summit",
    "Debate on economic reforms continues"
]

data = []

for _ in range(300):
    data.append([random.choice(sports), "Sports"])

for _ in range(300):
    data.append([random.choice(technology), "Technology"])

for _ in range(300):
    data.append([random.choice(business), "Business"])

for _ in range(300):
    data.append([random.choice(politics), "Politics"])

random.shuffle(data)

df = pd.DataFrame(data, columns=["News", "Category"])

df.to_csv("news_data.csv", index=False)

print("✅ Dataset generated successfully")
print(df.head())