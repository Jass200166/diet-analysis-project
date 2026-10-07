import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("All_Diets.csv")

# Convert nutrient columns to numeric
for col in ['Protein(g)', 'Carbs(g)', 'Fat(g)']:
    df[col] = pd.to_numeric(df[col], errors='coerce')
    df[col].fillna(df[col].mean(), inplace=True)

# Average macronutrients by diet
avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()

print("\nAverage Macronutrients:")
print(avg_macros)

# Top 5 protein recipes per diet
top5 = (
    df.sort_values('Protein(g)', ascending=False)
      .groupby('Diet_type')
      .head(5)
)

print("\nTop 5 Protein Recipes:")
print(top5[['Diet_type', 'Recipe_name', 'Protein(g)']])

# Highest protein diet
highest = avg_macros['Protein(g)'].idxmax()
print("\nHighest Protein Diet:", highest)

# Most common cuisine
common = df.groupby('Diet_type')['Cuisine_type'].agg(lambda x: x.mode().iloc[0])

print("\nMost Common Cuisine:")
print(common)

# Ratios
df['Protein_to_Carbs_ratio'] = df['Protein(g)'] / df['Carbs(g)']
df['Carbs_to_Fat_ratio'] = df['Carbs(g)'] / df['Fat(g)']

# Bar Chart
plt.figure(figsize=(10,6))
avg_macros.plot(kind='bar')
plt.title("Average Macronutrients by Diet Type")
plt.savefig("bar_chart.png")
plt.close()

# Heatmap
plt.figure(figsize=(10,6))
sns.heatmap(avg_macros, annot=True, cmap="Blues")
plt.title("Macronutrient Heatmap")
plt.savefig("heatmap.png")
plt.close()

# Scatter Plot
plt.figure(figsize=(10,6))
sns.scatterplot(
    data=top5,
    x='Protein(g)',
    y='Carbs(g)',
    hue='Cuisine_type'
)
plt.title("Top Protein Recipes")
plt.savefig("scatter.png")
plt.close()

print("\nCharts created successfully!")
