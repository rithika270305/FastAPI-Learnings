from fastapi import FastAPI,Path,Query,HTTPException
from typing import List,Dict,Optional,Annotated,Literal
import json
from pydantic import BaseModel,field_validator,model_validator,computed_field,Field
from fastapi.responses import JSONResponse
import pandas as pd
import pickle

# load ml model
with open("model.pkl",'rb') as f:
    model=pickle.load(f)

app=FastAPI()
tier_1_cities = ["Mumbai", "Delhi", "Bangalore", "Chennai", "Kolkata", "Hyderabad", "Pune"]
tier_2_cities = [
    "Jaipur", "Chandigarh", "Indore", "Lucknow", "Patna", "Ranchi", "Visakhapatnam", "Coimbatore",
    "Bhopal", "Nagpur", "Vadodara", "Surat", "Rajkot", "Jodhpur", "Raipur", "Amritsar", "Varanasi",
    "Agra", "Dehradun", "Mysore", "Jabalpur", "Guwahati", "Thiruvananthapuram", "Ludhiana", "Nashik",
    "Allahabad", "Udaipur", "Aurangabad", "Hubli", "Belgaum", "Salem", "Vijayawada", "Tiruchirappalli",
    "Bhavnagar", "Gwalior", "Dhanbad", "Bareilly", "Aligarh", "Gaya", "Kozhikode", "Warangal",
    "Kolhapur", "Bilaspur", "Jalandhar", "Noida", "Guntur", "Asansol", "Siliguri"
]

# create a pydantic model to validate incoming data
class userinput(BaseModel):
    age: Annotated[int,Field(...,gt=0,lt=120,description='age of the user')]
    weight:Annotated[float,Field(...,gt=0,description='weight of the user')]
    height:Annotated[float,Field(...,gt=0,lt=2.5,description='height of the user')]
    income_lpa:Annotated[float,Field(...,gt=0,description='annual income of the user')]
    smoker:Annotated[bool,Field(...,description='is the user smoker')]
    city:Annotated[str,Field(...,description='city of the user')]
    occupation:Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'],Field(...,description='occupation of the user')]
    
    @computed_field
    @property
    def bmi(self)->float:
        return self.weight/(self.height**2)
    
    @computed_field
    @property
    def lifestyle_risk(self)->str:
        if self.smoker and self.bmi>30:
            return "high"
        elif self.smoker and self.bmi>27:
            return "medium"
        else:
            return "low"
    
    @computed_field
    @property
    def age_group(self)->str:
        if self.age<25:
            return "young"
        elif self.age<45:
            return "adult"
        else:
            return "senior"
    
    @computed_field
    @property
    def city_tier(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3
        
@app.post('/predict')
def predict_premium(user:userinput):
    input_df=pd.DataFrame([{
        'bmi':user.bmi,
        'age_group':user.age_group,
        'lifestyle_risk':user.lifestyle_risk,
        'city_tier':user.city_tier,
        'income_lpa':user.income_lpa,
        'occupation':user.occupation



    }])
    prediction=model.predict(input_df)[0] #input df is our x_test and [0] as we get y_test from predict fuction
    return JSONResponse(status_code=200,content={'predicted_category':prediction})



