from pydantic import BaseModel
from datetime import datetime

class DrowsinessEventCreate(BaseModel):
    source:str
    status:str="drowsy"

class DrowsinessEventRead(BaseModel):
    id:int
    source:str
    status:str
    timestamp:datetime
    class Config:
        orm_mode=True
        