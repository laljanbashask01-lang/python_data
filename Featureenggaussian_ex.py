import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv('Titanic-Dataset.csv',usecols=['Pclass','Age','Fare','Survived'])
print(df.info())
print(df.isnull().sum())
df['Age'].fillna(df.Age.median(),inplace=True)
import scipy.stats as stat
import pylab
def plotdata(df,feature):
    plt.figure(figsize=(10,6))
    plt.subplot(1,2,1)
    df[feature].hist()
    plt.subplot(1,2,2)
    stat.probplot(df[feature],dist='norm',plot=pylab)
    plt.show()
plotdata(df,'Age')
#log transform
df['Age_log']=np.log(df['Age'])
plotdata(df,'Age_log')
#reciprocal
df['Age_rec']=1/df['Age']
plotdata(df,'Age_rec')
#square root
df['Age_sqt']=df['Age']**(1/2)
plotdata(df,'Age_sqt')
#exponential
df['Age_exp']=df['Age']**(1/1.2)
plotdata(df,'Age_exp')
#boxcox
df['Age_boxcox'].parameter=stat.boxcox(df['Age'])
plotdata(df,'Age_boxcox')



