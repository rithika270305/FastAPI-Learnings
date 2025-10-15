from pydantic import BaseModel,EmailStr,AnyUrl,Field,field_validator,model_validator,computed_field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel): #schema 
    name:str
    age:int
    weight:float
    height:float
    email:EmailStr
    married:bool=None
    allergies:List[str]
    contact:Dict[str,str]

    @field_validator('email')
    @classmethod
    def email_validator(cls,value):
        valid_domains=['hdfc.com','icici.com']
        domain_name=value.split('@')[-1]
        if domain_name not in valid_domains:
            raise ValueError('not a valid emailname')
        return value
    
    @field_validator('name')
    @classmethod
    def capitalize_name(cls,value):
        return value.upper()
    
    @model_validator(mode='after')
    @classmethod
    def validate_emergency_contact(cls,model):
        if model.age>60 and 'emergency' not in model.contact:
            raise ValueError("no emergency contact provided")
        return model

    @computed_field
    @property
    def calculate_bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi



def insert_patient_data(patient: Patient): #this is only type annotation
    print(patient.name)
    print(patient.age)
    print("bmi",patient.calculate_bmi) #calculated_bmi is attribute name
    print("inserted")

patient_info={'name':'nitish','age':70,'weight':64.4,'height':1.73,'email':'abc@hdfc.com','allergies':['pollen','dust'],'contact':{'email':'abc@icici.com','emergency':'99999'}}
p1=Patient(**patient_info) #automatically validate your data
insert_patient_data(p1)