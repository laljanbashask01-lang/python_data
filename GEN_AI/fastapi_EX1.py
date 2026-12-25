import uvicorn
from fastapi import FastAPI
application=FastAPI()

@application.get("/")
def read_root():
    return {"Hello": "World"}

@application.get("/welcome")
def welcome_user(name:str):
    return {"Welcome User": name}
if __name__ == "__main__":
    uvicorn.run("fastapi_EX1:application",host="127.0.0.1",port=8000,reload=True)


                