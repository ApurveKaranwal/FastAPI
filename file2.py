from fastapi import FastAPI
from pydantic import BaseModel
from datetime import date

app = FastAPI()

class User(BaseModel):
    id : int
    name : str
    joined : date

# second_user = {
#     "id" : "1",
#     "name" : "Apurve",
#     "joined" : "2026-01-06"
# }

# my_second_user = User(**second_user) this is a way to unpack dictionary (DICTIONARY UNPACKING OPERATOR)

@app.post("/display")
def display_user( usr: User):
    print(usr.id, usr.name, usr.joined)
