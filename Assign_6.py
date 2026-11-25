import pandas as pd

# Load dataset
df = pd.read_csv(r'C:\Users\CC\Documents\score.csv')
df.head()

# Check for null values
df.isnull()

# Fill missing values with 88
df.fillna(88)

# Drop rows with missing values
df.dropna()

# Filter scores > 80 and select specific columns
df[df['score'] > 80]
df[['name', 'score']]

# Sort by score descending
df.sort_values('score', ascending=False)

# Group by department and calculate mean score
df.groupby('department')['score'].mean()

# Drop rows where 'name' is missing
df.dropna(subset=['name'])

# Remove duplicate rows
df.drop_duplicates()

# Rename 'score' column to 'marks'
df.rename(columns={'score': 'marks'})

# Aggregate mean and max score by department
df.groupby('department').agg({'score': ['mean', 'max']})

# Sort by department (ascending) and score (descending)
df.sort_values(['department', 'score'], ascending=[True, False])
