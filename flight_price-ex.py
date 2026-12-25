import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
train_df=pd.read_excel('Data_Train.xlsx')
test_df=pd.read_excel('Test_Set.xlsx')
final_df=pd.merge(train_df,test_df,how='left')
print(final_df.head())
print(final_df.tail())
print(final_df.info())
final_df['Date']=final_df['Date_of_Journey'].str.split('/').str[0]
final_df['Month']=final_df['Date_of_Journey'].str.split('/').str[1]
final_df['Year']=final_df['Date_of_Journey'].str.split('/').str[2]
print(final_df.info())
final_df.drop('Date_of_Journey',axis=1,inplace=True)
final_df['Date']=final_df['Date'].astype(int)
final_df['Month']=final_df['Month'].astype(int)
final_df['Year']=final_df['Year'].astype(int)
print(final_df.info())
print(final_df.isnull().sum())
final_df['Arrival_Time']=final_df['Arrival_Time'].str.split(' ').str[0]
final_df['Hour']=final_df['Arrival_Time'].str.split(':').str[0]
final_df['Minutes']=final_df['Arrival_Time'].str.split(':').str[1]
final_df['Hour']=final_df['Minutes'].astype(int)
final_df['Minutes']=final_df['Minutes'].astype(int)
final_df.drop('Arrival_Time',axis=1,inplace=True)
print(final_df['Dep_Time'])
final_df['Dept_hour']=final_df['Dep_Time'].str.split(':').str[0]
final_df['Dept_min']=final_df['Dep_Time'].str.split(':').str[1]
final_df['Dept_hour']=final_df['Dept_hour'].astype(int)
final_df['Dept_min']=final_df['Dept_min'].astype(int)
final_df.drop('Dep_Time',axis=1,inplace=True)
print(final_df.info())
print(final_df['Total_Stops'].unique())
final_df['Total_Stops']=final_df['Total_Stops'].map({'non-stop':0,'1 stop':1,'2 stops':2,'3 stops':3,'4 stops':4,'Nan':0})
print(final_df['Total_Stops'].unique())
final_df.drop('Route',axis=1,inplace=True)
print(final_df['Additional_Info'].unique())
print(final_df['Duration'])
final_df['Duration_Hour']=final_df['Duration'].str.split(' ').str[0].str.split('h').str[0]
print(final_df[final_df['Duration_Hour']=='5m'])
final_df.drop(6480,axis=0,inplace=True)
final_df['Duration_Hour']=final_df['Duration_Hour'].astype(int)
final_df.drop('Duration',axis=1,inplace=True)
print(final_df.info())
#now work on with categorical features
from sklearn.preprocessing import LabelEncoder
labelencoder=LabelEncoder()
final_df['Airline']=labelencoder.fit_transform(final_df['Airline'])
final_df['Source']=labelencoder.fit_transform(final_df['Source'])
final_df['Destination']=labelencoder.fit_transform(final_df['Destination'])
final_df['Additional_Info']=labelencoder.fit_transform(final_df['Additional_Info'])
print(final_df.shape)
#data is converted to numeric
#print(final_df['Airline'])
print(final_df['Destination'])
print(final_df.info())