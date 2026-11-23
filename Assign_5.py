import pandas as pd

# ---------- Series ----------
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
print(s["b"])
# 20

# ---------- DataFrame ----------
df = pd.DataFrame({
    "name": ['Amit', 'Sara'],
    'score': [88, 89]})
print(df['score'])
# 0    88
# 1    89
# Name: score, dtype: int64

print(df.head(2))
#    name  score
# 0  Amit     88
# 1  Sara     89

print(df.tail(3))
#    name  score
# 0  Amit     88
# 1  Sara     89

# ---------- Reading a CSV ----------
# Change this path to wherever your score.csv lives
df = pd.read_csv(r'C:\Users\CC\Documents\score.csv')
print(df.head())
#    sr.no    name  score
# 0      1  Anjali     88
# 1      2    sara     89
# 2      3    Amit     90

# ---------- Writing a CSV ----------
df = pd.DataFrame({
    "name": ['Amit', 'Sara'],
    "score": [88, 89]})
df.to_csv('score.csv', index=False)
print(df.head())
#    name  score
# 0  Amit     88
# 1  Sara     89

# ---------- Inspecting a DataFrame ----------
print(df.describe())
#            score
# count   2.000000
# mean   88.500000
# std     0.707107
# min    88.000000
# 25%    88.250000
# 50%    88.500000
# 75%    88.750000
# max    89.000000

print(df.shape)
# (2, 2)

print(df.dtypes)
# name     object
# score     int64
# dtype: object

print(df.nunique)   # note: missing (), so this prints the method itself
# <bound method DataFrame.nunique of    name  score
# 0  Amit     88
# 1  Sara     89>
# With the parentheses, print(df.nunique()) gives:
# name     2
# score    2
# dtype: int64

print(df.columns)
# Index(['name', 'score'], dtype='object')

print(df.columns)
# Index(['name', 'score'], dtype='object')

print(df.sample(2))
# Row order is random, so yours may differ:
#    name  score
# 0  Amit     88
# 1  Sara     89
