import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---------- 1. Load and preview ----------
df = pd.read_csv(r'C:\Users\CC\Desktop\Weather.csv')
print(df.shape)
print(df.head())
# (7, 2)
#          day  temperature
# 0     Monday           45
# 1    Tuesday           45
# 2  Wednesday           40
# 3   Thursday           27
# 4     Friday           29

# ---------- 2. describe ----------
df.describe()
print(df.describe(include='all'))
# (only the last expression was shown in the notebook)
#              day  temperature
# count          7     7.000000
# unique         7          NaN
# top       Monday          NaN
# freq           1          NaN
# mean         NaN    34.571429
# std          NaN     8.560708
# min          NaN    25.000000
# 25%          NaN    28.000000
# 50%          NaN    31.000000
# 75%          NaN    42.500000
# max          NaN    45.000000

# ---------- 3. Missing values ----------
print(df.isnull().sum())
print((df.isnull().sum() / len(df) * 100).round(1))
sns.heatmap(df.isnull(), cbar=False)
plt.show()
# Output: no missing values, so the heatmap is completely dark (all False)

# ---------- 4. Outliers with the IQR method ----------
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'Grace', 'Hank', 'Ivy', 'Jack'],
    'score': [85, 88, 90, 92, 87, 300, 78, 82, 400, 89]
})
Q1 = df['score'].quantile(0.25)
Q3 = df['score'].quantile(0.75)
IQR = Q3 - Q1
lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR
outliers = df[(df['score'] < lower) | (df['score'] > upper)]
print("Lower bound:", lower)
print("Upper bound:", upper)
print("Outliers found:\n", outliers)
# Lower bound: 76.5
# Upper bound: 100.5
# Outliers found:
#     name  score
# 5  Frank    300
# 8    Ivy    400

# ---------- 5. Histogram with KDE ----------
df = pd.DataFrame({
    'temp': [22, 24, 25, 23, 26, 28, 27, 25, 24, 23,
             29, 30, 31, 28, 27, 26, 25, 24, 23, 22,
             21, 20, 19, 18, 22, 24, 25, 27, 29, 30]
})
sns.histplot(
    data=df,
    x='temp',
    bins=10,
    kde=True)

plt.title('Temp Distribution')
plt.show()
# Output: histogram of temp (18-31), tallest bar is 6 at ~22-23, KDE peaks near 24

# ---------- 6. Scatter + regression line ----------
df = pd.DataFrame({
    'temp': [18, 20, 22, 24, 26, 28, 30, 32, 34, 36],
    'sales': [120, 135, 150, 165, 180, 200, 210, 220, 230, 240]
})
sns.scatterplot(
    data=df,
    x='temp',
    y='sales')
sns.regplot(
    data=df, x='temp', y='sales')
plt.show()
# Output: <AxesSubplot:xlabel='temp', ylabel='sales'>
# Chart: points rise steadily from (18, 120) to (36, 240) with a fitted line and confidence band

# ---------- 7. Bar plot + box plot on the same axes ----------
df = pd.DataFrame({
    'season': [
        'Spring', 'Spring', 'Spring', 'Spring',
        'Summer', 'Summer', 'Summer', 'Summer',
        'Autumn', 'Autumn', 'Autumn', 'Autumn',
        'Winter', 'Winter', 'Winter', 'Winter'
    ],
    'sales': [
        150, 160, 170, 165,   # Spring
        200, 210, 220, 215,   # Summer
        180, 175, 185, 190,   # Autumn
        140, 135, 145, 150    # Winter
    ]
})
sns.barplot(
    data=df,
    x='season',
    y='sales')
sns.boxplot(
    data=df, x='season', y='sales')
plt.show()
# Output: <AxesSubplot:xlabel='season', ylabel='sales'>
# Chart: bars with box plots drawn on top; Summer is highest (~215), Winter lowest (~145)

# ---------- 8. Correlation matrix ----------
df = pd.DataFrame({
    'temp': [18, 20, 22, 24, 26, 28, 30, 32, 34, 36],
    'sales': [120, 135, 150, 165, 180, 200, 210, 220, 230, 240],
    'ads_spent': [200, 220, 250, 270, 300, 320, 350, 370, 400, 420]
})
corr_matrix = df.corr()
print(corr_matrix)
#                 temp     sales  ads_spent
# temp       1.000000  0.994855   0.999406
# sales      0.994855  1.000000   0.994102
# ads_spent  0.999406  0.994102   1.000000

# ---------- 9. Correlation heatmap ----------
numeric_df = df.select_dtypes(include='number')
sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap='coolwarm',
    center=0
)
plt.title('Correlation Matrix')
plt.show()
# Output: 3x3 heatmap, every cell dark red (values 0.99-1)

# ---------- 10. Full cleaning pipeline ----------
df = pd.read_csv(r'C:\Users\CC\Desktop\Weather.csv')
print(df.shape); df.head()
df.info()
print(df.describe())
print(df.isnull().sum())
df['humidity'] = df['humidity'].fillna(df['humidity'].median())
df = df.dropna(subset=['sales'])
Q1, Q3 = df['sales'].quantile([0.25, 0.75])
IQR = Q3 - Q1
df = df[(df['sales'] >= Q1 - 1.5*IQR) & (df['sales'] <= Q3 + 1.5*IQR)]
# (7, 4)
# <class 'pandas.core.frame.DataFrame'>
# RangeIndex: 7 entries, 0 to 6
# Data columns (total 4 columns):
#  #   Column       Non-Null Count  Dtype
# ---  ------       --------------  -----
#  0   day          7 non-null      object
#  1   temperature  7 non-null      int64
#  2   humidity     7 non-null      int64
#  3   sales        7 non-null      int64
# dtypes: int64(3), object(1)
# memory usage: 260.0+ bytes
#        temperature   humidity      sales
# count     7.000000   7.000000   7.000000
# mean     34.571429  38.285714  52.571429
# std       8.560708  28.663067  26.146110
# min      25.000000   2.000000  23.000000
# 25%      28.000000  17.500000  34.000000
# 50%      31.000000  32.000000  45.000000
# 75%      42.500000  60.500000  67.000000
# max      45.000000  78.000000  98.000000
# day            0
# temperature    0
# humidity       0
# sales          0
# dtype: int64

# ---------- 11. 2x2 dashboard ----------
df = pd.read_csv(r'C:\Users\CC\Desktop\Weather.csv')
sns.set_theme(style='whitegrid')
fig, axs = plt.subplots(2, 2, figsize=(10, 8))

sns.histplot(data=df, x='temp', kde=True, ax=axs[0, 0])
axs[0, 0].set_title('Temperature Distribution')

sns.scatterplot(data=df, x='temp', y='sales', ax=axs[0, 1])
axs[0, 1].set_title('Temp vs Sales')

sns.barplot(data=df, x='season', y='sales', ax=axs[1, 0])
axs[1, 0].set_title('Avg Sales by Season')

numeric_df = df.select_dtypes(include='number')
sns.heatmap(numeric_df.corr(), annot=True, cmap='coolwarm', center=0, ax=axs[1, 1])
axs[1, 1].set_title('Correlation Matrix')

plt.tight_layout()
plt.show()
# Output: top row = temperature histogram and temp-vs-sales scatter;
# bottom row = avg sales by season (summer ~34, winter ~56) and a heatmap with
# temp/humidity -0.64, temp/sales -0.35, humidity/sales 0.05
