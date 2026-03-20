import pandas as pd

df = pd.read_csv("data\kc_house_data.csv")

print("Dataset shape:", df.shape)
print("Columns:", df.columns)

print("Description:", df.describe())