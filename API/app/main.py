from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

@app.get('/ping')
async def read_goodbye():
    return {'status': 'ok'}

@app.get('/square/{number}')
async def square(num: int):
    return {'res': num**2}

@app.get('/fullname')
async def goodbye_name(name: str, surname: str):
    return {'res': f'{name} {surname}'}


class User(BaseModel):
    name: str
    age: int

@app.post('/user')
async def create_user(user: User):
    is_adult = user.age >= 18
    return {
        'name': user.name,
        'age': user.age,
        'is_adult': is_adult
    }


@app.get('/reverse/{text}')
async def reverse_text(text: str):
    reversed_text = text[::-1]
    return {'res': {reversed_text}}