import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df_train=pd.read_csv('Black_fridaytest.csv')
df_test=pd.read_csv('Black_fridaytrain.csv')
df=pd.merge(df_train,df_test,how='left')
#user id drop which is not necessary
df.drop(['User_ID'],axis=1,inplace=True)
print(df.head())
#gender categorto numeric
df['Gender']=df['Gender'].map({'F':0,'M':1})
print(df['Gender'])
#handle age category
df['Age']=df['Age'].map({'0-17':1,'18-25':2,'26-35':3,'36-45':4,'46-50':5,'51-55':6,'55+':7})
print(df['Age'].unique())
#one more way to handle age is labelencoder import from sklearn.preprocessing if u want check
#handle city category
df_city=pd.get_dummies(df['City_Category'],drop_first=True,)
pd.concat([df,df_city],axis=1)
print(df.columns)
df.drop(['City_Category'],axis=1,inplace=True)
print(df.columns)
print(df['Stay_In_Current_City_Years'].dtype)
print(df.isnull().sum())
print(df['Product_Category_2'].isnull().sum())
#handling missing for product-cate2 and 3
df['Product_Category_2']=df['Product_Category_2'].fillna(df['Product_Category_2']).mode()[0]
print(df['Product_Category_2'].isnull().sum())
df['Product_Category_3']=df['Product_Category_3'].fillna(df['Product_Category_3']).mode()[0]
df['Stay_In_Current_City_Years']=df['Stay_In_Current_City_Years'].str.replace('+','')
df.head()
df.info()
df['Stay_In_Current_City_Years']=df['Stay_In_Current_City_Years'].astype(int)
print(df.columns)
print(df.columns[-1])
print(df['Product_Category_1'])
sns.barplot(x='Age', y='Purchase', hue='Gender', data=df)
plt.show()
sns.barplot(x='Product_Category_2', y='Purchase', hue='Gender', data=df)
plt.show()
print(df)
##Feature Scaling 
df_test=df[df['Purchase'].isnull()]
df_train=df[~df['Purchase'].isnull()]
X=df_train.drop('Purchase',axis=1)
y=df_train['Purchase']
print(X.shape)
print(y.shape)
from sklearn.model_selection import train_test_split
X_train, X_test, y_train, y_test = train_test_split(
     X, y, test_size=0.33, random_state=42)
X_train.drop('Product_ID',axis=1,inplace=True)
X_test.drop('Product_ID',axis=1,inplace=True)

from sklearn.preprocessing import StandardScaler
sc=StandardScaler()
X_train=sc.fit_transform(X_train)
X_test=sc.transform(X_test)


