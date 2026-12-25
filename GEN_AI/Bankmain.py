import uvicorn
from fastapi import FastAPI
import numpy as np
from BankNoteclass import BankNoteclass
import pickle
import pandas as pd
app=FastAPI()
pickle_in=open('classifier.pkl','rb')
classifier=pickle.load(pickle_in)

@app.get('/')
def index():
    return {'message':'Hello, Welcome to Bank Note Authenticator'}
@app.get('/{name}')
def get_name(name: str):
    return {'Welcome to Bank Note Authenticator':f'{name}'}
@app.post('/predict')
def predict_banknote(data:BankNoteclass):
    data=data.dict()
    variance=data['variance']
    skewness=data['skewness']
    curtosis=data['curtosis']
    entropy=data['entropy']
    prediction=classifier.predict([[variance,skewness,curtosis,entropy]])
    if(prediction[0]==0):
        prediction="Authentic"
    else:
        prediction="Fake"
    return{
        'prediction':prediction
    }
if __name__=='__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)
    
