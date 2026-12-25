from pydantic import BaseModel
class BankNoteclass(BaseModel):
    variance:float
    skewness:float
    curtosis:float
    entropy:float
    