import pandas as pd

df = pd.read_csv("fetal_health.csv")
print(df.shape)
print(df.columns)
df.head()
df.isnull().sum()
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()
X_scaled = scaler.fit_transform(df.drop("fetal_health", axis=1))
df.describe()
df['fetal_health'].value_counts()
import matplotlib.pyplot as plt
import seaborn as sns

sns.countplot(x='fetal_health', data=df)
plt.title("Distribution of Fetal Health Classes")
plt.show()

sns.heatmap(df.corr(), cmap="coolwarm", annot=False)
plt.title("Correlation Heatmap")
plt.show()
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

X = df.drop("fetal_health", axis=1)
y = df["fetal_health"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = RandomForestClassifier()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))
import numpy as np

importances = model.feature_importances_
indices = np.argsort(importances)[::-1]
for i in indices[:10]:
    print(f"{X.columns[i]}: {importances[i]:.4f}")
