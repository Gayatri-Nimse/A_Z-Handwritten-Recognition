import pandas as pd

df = pd.read_csv("data/A_Z Handwritten Data.csv")

train = df.sample(frac=0.8, random_state=42)
test = df.drop(train.index)

train.to_csv("data/train.csv", index=False)
test.to_csv("data/test.csv", index=False)

print("Train and Test CSV files created successfully!")
