import pandas as pd
import numpy as np
df=pd.DataFrame(np.arange(0,20).reshape(4,5),index=['r1','r2','r3','r4'],columns=['c1','c2','c3','c4','c5'])
print(df.head())
print(df.shape)
print(df.info())
print(df.describe())
print(df[['c1','c2']])
print(df.iloc[2,2])
print(df['c2'].iloc[2])
print(df.isnull())
print(df['c1'].value_counts())
print(df.loc['r1'].value_counts())

