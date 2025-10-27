# FastAPI main entry
from fastapi import FastAPI
app = FastAPI()
@app.get('/')
def root():
    return {'message': 'Deriv Insight Pro API Running'}
