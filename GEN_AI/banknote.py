import pandas as pd
import numpy as np
df=pd.read_csv('BankNote_Authentication.csv')
print(df.head())
x=df.iloc[:,:-1]
y=df.iloc[:,-1]
from sklearn.model_selection import train_test_split
x_train,x_text,y_train,y_text= train_test_split(x,y,test_size=0.3,random_state=0)
from sklearn.ensemble import RandomForestClassifier
classifier=RandomForestClassifier()
classifier.fit(x_train,y_train)
y_pred=classifier.predict(x_text)
from sklearn.metrics import accuracy_score
score=accuracy_score(y_text,y_pred)
print(score)
import pickle
pickle_out=open('classifier.pkl','wb')
pickle.dump(classifier,pickle_out)
pickle_out.close()
print(classifier.predict([[2,3,4,1]]))