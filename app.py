from fastapi import FastAPI
import numpy as np

app = FastAPI()

@app.get('/')
def home():
    return {'message': 'ML Model API running'}

@app.get('/predict')
def predict(x: float):
    # Simple model: y = 2x + 1
    y = 2 * x + 1
    return {'input': x, 'prediction': y}