from fastapi import FastAPI,Path,HTTPException,Query
import json
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional 

class Patient(BaseModel):
    id:Annotated[str, Field(...,description='id of patient',examples=['P001'])]
    name:Annotated[str,Field(...,description='name of the patient')]
    city:Annotated[str,Field(...,description='city where the patient is living')]
    age:Annotated[int,Field(...,gt=0,description='age of the patient')]
    gender:Annotated[Literal['male','female','others'],Field(...,description='gender of the patient')]
    height:Annotated[float,Field(...,gt=0,description='height in meters')]
    weight:Annotated[float,Field(...,gt=0,description='weight in kgs')]

    @computed_field
    @property
    def bmi(self)->float:
        return round(self.weight/self.height**2,2)
    @computed_field
    @property
    def verdict(self)->str:
        if self.bmi<18.5:
            return 'underweight'
        elif self.bmi<25:
            return 'normal'
        else:
            return 'obese'

class patient_update(BaseModel):
    
    name:Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str],Field(default=None)]
    age:Annotated[Optional[int],Field(default=None,gt=0)]
    gender:Annotated[Optional[Literal['male','female','others']],Field(default=None)]
    height:Annotated[Optional[float],Field(default=None,gt=0)]
    weight:Annotated[Optional[float],Field(default=None,gt=0)]


app = FastAPI()

def load_data():
    with open("patient.json",'r') as f:
        data=json.load(f)
    return data

def save_data(data):
    with open("patien.json",'w') as f:
        json.dump(data,f)

@app.get("/")
def read_root():
    return {"message": "Patient Management System"}

@app.get("/about")
def read_root() :
    return {"message": "A fully functional working patients api"}

@app.get("/view")
def view():
    data=load_data()
    return data
@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description='ID OF PATIENT',example='P001')):
    data=load_data()
    print("Keys in JSON:", data.keys())
    patient_id = patient_id.upper() # we are first loading all patients data
    if patient_id in data: #patient data is key here
        return data[patient_id]
    raise HTTPException(status_code=404,detail='patient data not found')

@app.get("/sort")
def sort_patients(sort_by : str=Query(...,description='sort on basis of height,weight or bmi'),
                  order: str=Query(description='sort by asc or dcs')):
    valid_f=['height','weight','bmi']
    if sort_by not in valid_f:
        raise HTTPException(status_code=400,detail='Invalid field')
    if order not in ['asc','dsc']:
        raise HTTPException(status_code=400,detail='Invalid order select')
    data=load_data()
    sort_order=True if order=='dsc' else False
    sorted_data=sorted(data.values(),key=lambda x: x.get(sort_by,0),reverse=sort_order)
    return sorted_data

@app.post("/create")
def create_patient(patient:Patient):
     #load existing
     data=load_data()


     #check if patient already exists
     if patient.id in data:
         raise HTTPException(status_code=400,detail='patient already exist')


     #add new to db
     data[patient.id]=patient.model_dump(exclude=['id'])

     #save to json file
     save_data(data)

     return JSONResponse(status_code=201,content={'message':'patient sucessfully created!'})

@app.put('/edit/{patient_id}')
def update_patient(patient_id:str, p_update:patient_update):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='patient id not found')
    existing_p_info=data[patient_id]
    updated_p_info=p_update.model_dump(exclude_unset=True) # removes values that are not given through api
    for key,value in updated_p_info.items():
        existing_p_info[key]=value 
    # existing_p_info -> fields not updated like bmi&verdict -> pydantic model where firlds are recompuuted -> back to dict by model.dump()
    existing_p_info['id']=patient_id
    patient_pydantic =Patient(**existing_p_info)
    existing_p_info=patient_pydantic.model_dump(exclude='id')

    data[patient_id]=existing_p_info
    save_data(data)

    return JSONResponse(status_code=200, content={'message': 'patient detail updated'})

@app.delete('/delete_patient/{patient_id}')
def delete_patient_info(patient_id:str):
    data=load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404,detail='resource not found')
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200,content={'message':'patient id removed sucessfully'})

