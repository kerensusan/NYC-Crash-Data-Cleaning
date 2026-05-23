
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load dataset
df = pd.read_csv("NYC+Accidents+2020.csv.zip")   # replace with your file name

# Step 2: Explore
print(df.head())
print(df.info())

# Step 3: Clean
df.drop_duplicates(inplace=True)   # remove duplicate rows
df.fillna({
    'BOROUGH': 'Unknown',
    'ZIP CODE': df['ZIP CODE'].median()
}, inplace=True)

   # fill missing boroughs
  # fill missing zip codes

# Step 4: Convert date/time
df['CRASH DATE'] = pd.to_datetime(df['CRASH DATE'], errors='coerce')
df['CRASH TIME'] = pd.to_datetime(df['CRASH TIME'], format='%H:%M:%S', errors='coerce').dt.time
# Option 1: Assign back
df['LATITUDE'] = df['LATITUDE'].fillna(df['LATITUDE'].mean())
df['LONGITUDE'] = df['LONGITUDE'].fillna(df['LONGITUDE'].mean())

# Option 2: Use fillna with dict
df.fillna({
    'LATITUDE': df['LATITUDE'].mean(),
    'LONGITUDE': df['LONGITUDE'].mean()
}, inplace=True)


# Only numeric columns
numeric_df = df.select_dtypes(include=['int64','float64'])

plt.figure(figsize=(10,6))
sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap of Crash Dataset")
plt.show()
sns.boxplot(x=df['NUMBER OF PERSONS INJURED'])
plt.show()
sns.countplot(x='BOROUGH', data=df)
plt.title("Crashes by Borough")
plt.show()
df[['NUMBER OF PERSONS INJURED','NUMBER OF PERSONS KILLED']].sum().plot(kind='bar')
plt.title("Total Injuries vs Fatalities")
plt.show()
sns.heatmap(df.corr(), annot=True, cmap="coolwarm")
plt.show()



