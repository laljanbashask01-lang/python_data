import numpy as np
import pandas as pd
from io import StringIO,BytesIO
l=[1,2,3,4,5]
a=np.array(l)
b=np.arange(0,20).reshape(5,4)
print(b)
print(b[2:,2:4])
df=pd.DataFrame(np.arange(0,12).reshape(3,4),index=['a','b','c'],columns=['1','2','3','4'])
print(df.head())
print(df.loc['a'])
print(df.iloc[2:,1:2])
print(df.info())
print(df.describe())
print(df['1'].value_counts)
print(pd.read_csv('test1.csv'))
data=('c1,c2,c3\n' 'x,y,z\n' '1,2,3\n')
print(data)
print(type(data))
print(pd.read_csv(StringIO(data), usecols=lambda x : x.upper() in ['c1','c2']))
print(pd.read_csv(StringIO(data),index_col=0))

