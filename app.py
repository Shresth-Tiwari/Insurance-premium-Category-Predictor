
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles  
from fastapi.responses import FileResponse,JSONResponse
from pathlib import Path
from schema.user_input import client
from schema.prediction_response import PredictionResponse
import pandas as pd
import json
from model.predict import model,Model_version, output


app=FastAPI()

Base_dir=Path(__file__).resolve().parent
print(Base_dir)

#app.mount("/static", StaticFiles(directory=Base_dir / "static"), name="static")

# def Load_Data():
#     data=pd.read_csv(r"C:\Users\shres\OneDrive\Desktop\fastapitut\ml_fastapi\insurance.csv",names=['age','weight','height','income_lpa','smoker','city','occupation','insurance_premium_category'],header=None)
#     return data.to_json()
# print(Load_Data())

# @app.get("/show")
# def alldata():
#     return json.loads(Load_Data())

# @app.get("/")
# def main():
#     return FileResponse(Base_dir / "templates" / "form.html")

@app.get("/")
def home():
    return FileResponse(Base_dir / "templates" / "form.html")

@app.get("/health")
def health_check():
    return {
        "status":"OK",
        "version":Model_version,
        "model_loaded":model is not None
    }


@app.post('/predict',response_model=PredictionResponse)
def getting(clientt:client):
    pre=output({
        "bmi": clientt.bmi,
        "age_group": clientt.age_group,
        "lifestyle_risk": clientt.lifestyle_risk,
        "city_tier": clientt.city_tier,
        "income_lpa": clientt.income_lpa, 
        "occupation": clientt.occupation
        })
    print(pre)
    return JSONResponse(status_code=200, content={'prediction': pre})
    # except Exception as e:
    #     JSONResponse(status_code=500,content=str(e))