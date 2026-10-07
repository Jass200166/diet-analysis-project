import pandas as pd
import json
import os

df = pd.read_csv("All_Diets.csv")

for col in ['Protein(g)', 'Carbs(g)', 'Fat(g)']:
    df[col] = pd.to_numeric(df[col], errors='coerce')

result = (
    df.groupby('Diet_type')
    [['Protein(g)', 'Carbs(g)', 'Fat(g)']]
    .mean()
    .reset_index()
)

os.makedirs("simulated_nosql", exist_ok=True)

with open("simulated_nosql/results.json", "w") as f:
    json.dump(
        result.to_dict(orient="records"),
        f,
        indent=4
    )

print("Data processed successfully")
