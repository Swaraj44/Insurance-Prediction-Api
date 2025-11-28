from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from schema.user_input import UserInput,Profile
from config.city_tire import tier_1_cities,tier_2_cities
from config.currency_converter import Number_to_Money

import pickle
import pandas as pd
import json

# import the ml model
with open('Model/model.pkl', 'rb') as f: 
    model = pickle.load(f)

app = FastAPI()




@app.post('/predict')
def predict_premium(data: UserInput):

    input_df = pd.DataFrame([{
        'bmi': data.bmi,
        'age_group': data.age_group,
        'lifestyle_risk': data.lifestyle_risk,
        'city_tier': data.city_tier,
        'income_lpa': data.income_lpa,
        'occupation': data.occupation
    }])

    prediction = model.predict(input_df)[0]

    return JSONResponse(status_code=200, content={'predicted_category': prediction})

@app.get('/')
def home():
    return{'message':'Insurance Possiblity Prediction'}

@app.get("/health")
def health_check():
    return {'status':'ok',
            'model version':'1.0.0'}
    
@app.post("/currency_conversion")
def Number_Converter(money):
    n=float(money)
    n1 = "{:.2f}".format(n)
    tk=Number_to_Money(n1)
    data_set={'input':money,'convert':tk}
    json_dump=json.dumps(data_set)
    return json_dump

@app.get("/bangla_currency_conversion/{money}")
def Number_Converter(money):
    n=float(money)
    n1 = "{:.2f}".format(n)
    tk=Number_to_Money(n1)
    data_set={'input':money,'convert':tk}
    json_dump=json.dumps(data_set)
    return json_dump

@app.post("/Pridict_potentioal_customer")
def customer(cust:Profile):
    
    input_df = pd.DataFrame([{
        'bmi': 22.5,
        'age_group': cust.age_group,
        'lifestyle_risk': "medium",
        'city_tier': cust.city_tier,
        'income_lpa': cust.income_lpa,
        'occupation': cust.occupation
    }])

    prediction = model.predict(input_df)[0]

    return JSONResponse(status_code=200, content={'predicted_category': prediction})
    
