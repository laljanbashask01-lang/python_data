import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
#display all columns of dataframe 
pd.pandas.set_option('display.max_columns',None)
dataset=pd.read_csv('train.csv')
print(dataset.shape)
print(dataset.head())

#find missing
features_with_na=[features for features in dataset.columns if dataset[features].isnull().sum()!=0] #we are getting names of features(columns) which are havingg none
for feature in features_with_na: # find mean 
    print(feature,np.round(dataset[feature].isnull().mean(),4),'%missing-value')
#relation between missing ad sale
'''for feature in features_with_na:
    data=dataset.copy()
    ''' #Group rows in the data based on unique values in a specific feature (column)
#['salesprice']	Select only the SalePrice column after grouping
#.median()	Calculate the median SalePrice for each group
#.plot.bar()	Plot the grouped median SalePrice values as a bar chart'''
'''data[feature]=np.where(data[feature].isnull(),1,0) #check how many none in feature col in dataset
    data.groupby(feature)['SalePrice'].median().plot.bar() # 
    plt.title(feature)
    plt.show()'''
#drop the id feature which is not required
print("id len is {}".format(len(dataset.Id)))
#find out how many numerical variables are available in the features
numerical_features=[features for features in dataset.columns if dataset[features].dtype !='O']
print(len(numerical_features))
print(dataset[numerical_features].head())
#find the year feature
year_features=[features for features in dataset.columns if 'Yr' in features or 'Year' in features ]
print(year_features)
'''dataset.groupby('YrSold')['SalePrice'].median().plot()
plt.xlabel("year sold")
plt.ylabel('median house price')
plt.title('house price vs year')
plt.show()'''
#compare the difference between between all year features with yrsold
'''for features in year_features:
    if features != 'YrSold':
        data=dataset.copy()
        data[features]=data['YrSold']-data[features]
        plt.scatter(data[features],data['SalePrice'])
        plt.xlabel('feature')
        plt.ylabel('sale price')
        plt.show()'''

#find descrete variables
discrete_var=[feature for feature in numerical_features if dataset[feature].nunique()< 25  not in year_features+['Id']  ]
print(len(discrete_var))
print(dataset[discrete_var].head())
#let find relation between them and saleprice
'''for feature in discrete_var:
    data=dataset.copy()
    data.groupby(feature)['SalePrice'].median().plot.bar()
    plt.xlabel(feature)
    plt.ylabel('saleprice')
    plt.show()'''
#find continuous var
continuous_var=[feature for feature in numerical_features if feature not in discrete_var+year_features+['Id']]
print(len(continuous_var))
'''for i in continuous_var:
    data=dataset.copy()
    data[i].hist(bins=25)
    plt.xlabel(feature)
    plt.ylabel('count')
    plt.title(feature)
    plt.show()'''
#logarithmic transformation which show bigvalues to small
'''for feature in continuous_var:
    data=dataset.copy()
    if 0 in data[feature].unique():
        pass
    data[feature]=np.log(data[feature])
    data['SalePrice']=np.log(data['SalePrice'])
    plt.scatter(data[feature],data['SalePrice'])
    plt.xlabel(feature)
    plt.ylabel('sale price')
    plt.title(feature)
    plt.show()'''
#finding the outliers
'''for feature in continuous_var:
    data=dataset.copy()
    if 0 in data[feature].unique():
        pass
    else:
         data[feature]=np.log(data[feature])
         data.boxplot(column=feature)
         plt.xlabel(feature)
         plt.ylabel(feature)
         plt.show()'''
#categorical var
categorical_var=[feature for feature in dataset.columns if dataset[feature].dtype== 'O']
print(categorical_var)
print(dataset[categorical_var].head())
print(len(categorical_var))
for feature in categorical_var:
    #cardinality means how many uniques are there
    print("the feature is {} and length of unique no is {}".format(feature,len(dataset[feature].unique())))
