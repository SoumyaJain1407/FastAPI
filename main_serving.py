from fastapi import FastAPI
from ioschemas import InputSchema,OutputSchema
from predict import make_prediction, make_batch_prediction
from typing import List

app = FastAPI()

@app.get('/')
def index():
    return {'message':'welcome to the ml model prediction app'}


@app.post('/prediction',response_model=OutputSchema)
def predict(user_input:InputSchema):
    prediction = make_prediction(user_input.model_dump())
    return OutputSchema(predicted_price=round(prediction,2))

@app.post('batch_prediction',response_model=list[OutputSchema])
def batch_predict(user_inputs: list[InputSchema]):
    predictions = make_batch_prediction([x.model_dump() for x in user_inputs])
    return [OutputSchema(predicted_price=round(predictions,2)) for prediction in predictions ]