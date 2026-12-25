from sklearn.preprocessing import MinMaxScaler
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
pd.pandas.set_option('display.max_columns',None)
dataset=pd.read_csv('train.csv')
#first find missing values for categirical features
categorical_features_nan=[features for features in dataset.columns if dataset[features].isnull().sum()>1 and dataset[features].dtypes=='O']
for feature in categorical_features_nan:
    print(feature,np.round(dataset[feature].isnull().mean(),4),'%missing-value')
#handling the missing values like change the 0 with missing
def categorical_replace_missing(dataset,features_nan):
    data=dataset.copy()
    data[features_nan]=data[features_nan].fillna("missing")
    return data
dataset=categorical_replace_missing(dataset,categorical_features_nan)
print(dataset[categorical_features_nan].isnull().sum())
print(dataset[categorical_features_nan].head())
#find missing values for numerical
numerical_fatures_nan=[features for features in dataset.columns if dataset[features].isnull().sum()> 1 and dataset[features].dtypes !='O']
for feature in numerical_fatures_nan:
    print(feature,np.round(dataset[feature].isnull().mean(),4),'%missingvalue')
#handling the missing for numeric create a new feature before that findout median or mode because it has a outliers
for feature in numerical_fatures_nan:
    median_value=dataset[feature].median()
    dataset[feature+'nan']=np.where(dataset[feature].isnull(),1,0)
    dataset[feature]=dataset[feature].fillna(median_value)
print(dataset[numerical_fatures_nan].isnull().sum())
print(dataset[numerical_fatures_nan].head())
#print(dataset.head(50))
# temporal var meand mostly on datetime
temporal_var=['YearBuilt','YearRemodAdd','GarageYrBlt']
for feature in temporal_var:
    dataset[feature]=dataset['YrSold']-dataset[feature]
    print(dataset[['YearBuilt','YearRemodAdd','GarageYrBlt']].head())
# perform log on numerical var for some feature are skewed
num_features=['LotFrontage','LotArea','1stFlrSF','GrLivArea','SalePrice']
for feature in num_features:
    dataset[feature]=np.log(dataset[feature])
print(dataset[num_features].head())

#Handling rare categorical feature
#means have to change the var which is <1%
categorical_features=[features for features in dataset.columns if dataset[features].dtypes=='O']
for features in categorical_features:
    temp=dataset.groupby(features)['SalePrice'].count()/len(dataset)
    temp_df=temp[temp>0.01].index
    dataset[features]=np.where(dataset[features].isin(temp_df),dataset[features],'rare_cat')
#print(dataset.head())
#handling the feature scaling
scaler = MinMaxScaler()

# Select only numerical features (excluding 'Id' and 'SalePrice')
feature_scale = [feature for feature in dataset.select_dtypes(include=['int64', 'float64']).columns if feature not in ['Id', 'SalePrice']]

# Fit and transform
scaler.fit(dataset[feature_scale])

# Combine scaled data with 'Id' and 'SalePrice'
data = pd.concat([
    dataset[['Id', 'SalePrice']].reset_index(drop=True),
    pd.DataFrame(scaler.transform(dataset[feature_scale]), columns=feature_scale)
], axis=1)

print(data.head())
data.to_csv('x-train.csv',index=False)
#laaso no underatand clearly watch in ml playlist
