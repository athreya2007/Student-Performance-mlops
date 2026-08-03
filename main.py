import pandas as pd
import seaborn as sns
df = pd.read_csv("data/raw/StudentsPerformance.csv")
print(df.columns)
import matplotlib.pyplot as plt
print(df.select_dtypes(include=["int64", "float64"]).columns)
print(df.describe())
df.hist(figsize=(10,5))
corr = df.corr(numeric_only=True)
print(corr)
sns.heatmap(corr,
            annot=True,
            cmap="coolwarm",
            fmt=".2f")
plt.show()
sns.scatterplot(x="reading score",
                y="math score",
                data=df)
plt.show()
sns.scatterplot(x="writing score",
                y="math score",
                data=df)
plt.show()