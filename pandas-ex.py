import numpy as np
import pandas as pd
df=pd.DataFrame(np.arange(0,30).reshape(5,6),index=['R1','R2','R3','R4','R5'],columns=['C1','C2','C3','C4','C5','C6'])
print(df.head())
df.to_csv('test1.csv')
print(df.loc['R1'])
print(df.iloc[3:,2:5])# retriving particular row to columns
print(df.iloc[2:,3:5].values)# convert dataframes to array
print(df.isnull())
data = pd.Series(['apple', 'banana', 'apple', 'orange', 'banana', 'apple'])

counts = data.value_counts()
print(counts)