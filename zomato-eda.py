import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv('zomato.csv',encoding='latin-1')
print(df.head())
print(df.columns)
print(df.describe()) #5 sum getting for numerical features
print(df.dtypes)
print(df.isnull().sum())
null=[features for features in df.columns if df[features].isnull().sum()>0]
print(null)
sns.heatmap(df.isnull(),yticklabels=False,cbar=False,cmap='viridis')
plt.show()
df_country = pd.read_excel('Country-Code.xlsx')
print(df_country.head())
#combine 2 datasets
final_df=pd.merge(df,df_country,on='Country Code',how='left')
print(final_df.head(2))
country_index=final_df.Country.value_counts().index
country_value=final_df.Country.value_counts().values
plt.pie(country_value[:3],labels=country_index[:3])
plt.show()
print(final_df.columns)
ratings=final_df.groupby(['Aggregate rating','Rating color','Rating text']).size().reset_index().rename(columns={0:'Rating Count'})
sns.barplot(x='Aggregate rating',y='Rating Count',data=ratings)
plt.show()
sns.countplot(x='Rating color',data=ratings,palette=['blue','red','orange','yellow'])
plt.show()
country_name = final_df[final_df['Aggregate rating'] == 0]['Country'].unique()
print(country_name)
print(final_df.groupby(['Currency','Country']).size().reset_index())
print(final_df[final_df['Has Online delivery']=='Yes']['Country'].unique())

