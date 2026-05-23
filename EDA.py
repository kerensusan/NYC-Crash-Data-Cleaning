import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("NYC+Accidents+2020.csv.zip")
df.head()
df = df.drop_duplicates()
df['BOROUGH'] = df['BOROUGH'].fillna("Unknown")
df['CRASH_HOUR'] = pd.to_datetime(df['CRASH TIME'], format='%H:%M:%S', errors='coerce').dt.hour
df['CRASH_DAY'] = pd.to_datetime(df['CRASH DATE'], errors='coerce').dt.day_name()
df.describe()
df['BOROUGH'].value_counts()
sns.countplot(x='BOROUGH', data=df)
plt.title("Crashes by Borough")
plt.savefig("figures/crashes_by_borough.png")
plt.show()

sns.countplot(x='CRASH_HOUR', data=df)
plt.title("Crashes by Hour of Day")
plt.savefig("figures/crashes_by_hour.png")
plt.show()

df[['NUMBER OF PERSONS INJURED','NUMBER OF PERSONS KILLED']].sum().plot(kind='bar')
plt.title("Total Injuries vs Fatalities")
plt.savefig("figures/injuries_vs_fatalities.png")
plt.show()

numeric_df = df.select_dtypes(include=['int64','float64'])
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.savefig("figures/correlation_heatmap.png")
plt.show()


