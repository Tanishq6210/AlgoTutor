import numpy as np
import pandas as pd

marks = np.array([
    [80, 85, 43],             
    [90, 95, 78]
    ])

# axis -> 1 (Row-wise operation), 0 -> Column-wise operation

# print(marks.sum(axis=1))

# print(marks.sum(axis=0))


df = pd.read_csv("students.csv")
# print(df.head())
# print(df.info())
print(df.describe())