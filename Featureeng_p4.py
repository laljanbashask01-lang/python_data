import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('Titanic-Dataset.csv',usecols=['Pclass','Age','Fare','Survived'])
print(df.info())
print(df.isnull().sum())
df['Age'].fillna(df.Age.median(),inplace=True)
#transform to standard
from sklearn.preprocessing import StandardScaler
sc=StandardScaler()
df_trans=pd.DataFrame(sc.fit_transform(df),columns=df.columns)
print(df_trans.head())
'''
plt.hist(df_trans,bins=20)
plt.show()
plt.hist(df_trans['Age'],bins=20)
plt.show()
plt.hist(df_trans['Fare'],bins=20)
plt.show()
plt.hist(df_trans['Survived'],bins=20)
plt.show()'''
#transform to normal
from sklearn.preprocessing import MinMaxScaler
minmax=MinMaxScaler()
df_minmax=pd.DataFrame(minmax.fit_transform(df),columns=df.columns)
print(df_minmax.head())
'''
plt.hist(df_minmax,bins=20)
plt.show()
plt.hist(df_minmax['Age'],bins=20)
plt.show()
plt.hist(df_minmax['Pclass'],bins=20)
plt.show()
plt.hist(df_minmax['Survived'],bins=20)
plt.show()'''
# transform to robust
from sklearn.preprocessing import RobustScaler
rc=RobustScaler()
df_robust=pd.DataFrame(rc.fit_transform(df),columns=df.columns)
print(df_robust.head())
plt.hist(df['Age'],bins=20)
plt.show()
plt.hist(df['Fare'],bins=20)
plt.show()
plt.hist(df['Pclass'],bins=20)
plt.show()

