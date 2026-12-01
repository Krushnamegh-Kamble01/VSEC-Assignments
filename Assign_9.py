import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ---------- 1. lineplot with one point per hue ----------
data = {
    'month': ['Jan', 'Feb', 'Mar'],
    'sales': [120, 150, 170],
    'region': ['North', 'South', 'East']
}
df = pd.DataFrame(data)
sns.lineplot(data=df, x='month', y='sales', hue='region')
plt.show()
# Output: EMPTY plot with a legend (North/South/East). Each region has only one
# point, so there is no line to draw.

# ---------- 2. Same idea with plain matplotlib ----------
data = {
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [100, 120, 150, 130, 170, 160],
    "region": ["East", "East", "East", "West", "West", "West"]
}
df = pd.DataFrame(data)

for region in df['region'].unique():
    subset = df[df['region'] == region]
    plt.plot(subset['month'], subset['sales'],
             label=region)

plt.xlabel('Month')
plt.ylabel('Sales')
plt.title('Monthly Sales')
plt.legend()
plt.show()
# Output: "Monthly Sales" - East line Jan-Mar (100 -> 150), West line Apr-Jun (130 -> 170 -> 160)

# ---------- 3. seaborn lineplot with hue ----------
sns.lineplot(data=df, x='month',
             y='sales', hue='region')

plt.title('Monthly Sales')
plt.show()
# Output: same two lines, legend titled "region", axis labels "month" / "sales"

# ---------- 4. Custom axis labels ----------
sns.lineplot(
    data=df,
    x='month',
    y='sales',
    hue='region')

plt.xlabel('Month')
plt.ylabel('Sales')
plt.title('Monthly Sales')
plt.show()
# Output: same chart with capitalised "Month" / "Sales" labels

# ---------- 5. scatterplot with hue, size and style ----------
data = {
    'hours_studied': [2, 3, 4, 5, 6, 7, 8, 9],
    'score': [50, 55, 60, 65, 70, 75, 80, 85],
    'gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
    'attendance': [80, 90, 85, 95, 88, 92, 86, 94]
}
sns.scatterplot(
    data=data,
    x='hours_studied',
    y='score',
    hue='gender',
    size='attendance',
    style='gender'
)

plt.show()
# Output: points rise from (2, 50) to (9, 85); Male = blue circles, Female = orange
# crosses, marker size scaled by attendance (legend shows 80-95)

# ---------- 6. barplot (this cell raised an error in the notebook) ----------
data = {
    'dept': ['HR', 'HR', 'HR', 'IT', 'IT', 'IT', 'Finance', 'Finance', 'Finance'],
    'score': [70, 75, 80, 85, 88, 90, 65, 68, 72]
}
# In the notebook this was data=df (the OLD dataframe from cell 2, which has no
# 'dept' column), so it failed with:
#   ValueError: Could not interpret input 'dept'
# Fixed version: convert the new dict to a DataFrame and use that.
df = pd.DataFrame(data)
sns.barplot(
    data=df,
    x='dept',
    y='score',
    estimator='mean',
    errorbar='ci'     # needs seaborn >= 0.12; on older versions use ci=95
)
plt.title('Avg Score by Dept')
plt.show()
# Output: bars for HR (75), IT (87.67), Finance (68.33) with error bars

# ---------- 7. histplot with kde ----------
data = {
    'score': [75, 87, 98, 56, 87, 98, 80, 90, 100]
}
sns.histplot(
    data=data,
    x='score',
    bins=5,
    kde=True,
    color='orange')

plt.title('Score Distribution')
plt.show()
# Output: orange histogram (5 bins, 56-100) with a KDE curve peaking near 90

# ---------- 8. boxplot ----------
df = {
    'dept': ['CE', 'AIDS', 'IT', 'ENTC'],
    'score': [98, 97, 96, 95]
}

sns.boxplot(
    data=df,
    x='dept',
    y='score')

plt.title('Score Spread by dept')
plt.show()
# Output: four flat lines (one value per dept: 98, 97, 96, 95), no real boxes

# ---------- 9. All five charts from one dict ----------
df = {
    'dept': ['CE', 'AIDS', 'IT', 'ENTC'],
    'scores': [98, 97, 96, 95],
    'hours_studied': [2, 3, 4, 5, 6, 7, 8, 9],
    'score': [50, 55, 60, 65, 70, 75, 80, 85],
    'gender': ['Male', 'Female', 'Male', 'Female', 'Male', 'Female', 'Male', 'Female'],
    'attendance': [80, 90, 85, 95, 88, 92, 86, 94],
    "month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "sales": [100, 120, 150, 130, 170, 160],
    "region": ["East", "East", "East", "West", "West", "West"]
}

sns.set_theme(style='whitegrid')

sns.lineplot(data=df, x='month', y='sales', hue='region')
plt.title('Monthly Sales'); plt.show()
# Output: East/West lines on a white grid

sns.scatterplot(data=df, x='hours_studied', y='score', hue='gender')
plt.title('Hours vs Score'); plt.show()
# Output: Male (blue) / Female (orange) points rising from (2, 50) to (9, 85)

sns.barplot(data=df, x='dept', y='scores')
plt.title('Average Score by Dept'); plt.show()
# Output: four bars CE 98, AIDS 97, IT 96, ENTC 95

sns.histplot(data=df, x='scores', bins=10, kde=True)
plt.title('Score Distribution'); plt.show()
# Output: four thin bars at 95, 96, 97, 98 with a flat KDE curve

sns.boxplot(data=df, x='dept', y='scores')
plt.title('Score Spread by Dept'); plt.show()
# Output: four flat lines at 98, 97, 96, 95

# ---------- 10. Dashboard: boxplot + scatterplot ----------
df = {
    'dept': ['HR', 'HR', 'HR', 'IT', 'IT', 'IT', 'Finance', 'Finance', 'Finance'],
    'score': [70, 75, 80, 85, 88, 90, 65, 68, 72],
    'hours_studied': [5, 6, 7, 8, 9, 10, 4, 5, 6]
}

sns.set_theme(style='ticks', palette='deep')
fig, axs = plt.subplots(1, 2, figsize=(10, 4))

sns.boxplot(data=df, x='dept', y='score', ax=axs[0])
axs[0].set_title('Score Spread by Dept')

sns.scatterplot(data=df, x='hours_studied', y='score',
                hue='dept', style='dept', ax=axs[1])
axs[1].set_title('Hours vs Score by Dept')

sns.despine()
fig.suptitle('Assignment 09 Dashboard')
plt.tight_layout()
plt.show()
# Output: "Assignment 09 Dashboard" - boxplots for HR / IT / Finance on the left,
# scatter of hours vs score coloured and styled by dept on the right
