import pandas as pd
import json
data={"id": 1, "name": "Alice", "age": 25, "score": 85.5, "joined": "2023-01-10"}

df1=pd.read_csv("https://gist.githubusercontent.com/tijptjik/9408623/raw/b237fa5848349a14a14e5d4107dc7897c21951f5/wine.csv",header=None)
#print(df1.head())
#df1.to_csv('wine.csv')
#print(df1.iloc[3:,3:5])
#dfhtml=pd.read_html("https://www.infoplease.com/geography/largest-countries-world.html",header=None)
#print(dfhtml.head())
#print(df1.to_json(orient='records'))
print(df1.to_json(orient='index'))
dfhtml=pd.read_html("https://fdic.gov/bank-failures/failed-bank-list",header=None)
print(dfhtml)




