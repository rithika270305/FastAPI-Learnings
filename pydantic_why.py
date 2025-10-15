from pydantic import BaseModel,EmailStr,AnyUrl,Field
from typing import List,Dict,Optional,Annotated
class Patient(BaseModel): #schema 
    name:str=Annotated[str,Field(max_length=50,title='name of patient',description='enter name of patient',examples=['Xyx','Abc'])] #type validation
    age:int=Field(gt=0, lt=120) # by default all are required
    weight:Annotated[float,Field(gt=0,strict=True)]#data validation
    email:EmailStr
    married: Annotated[bool,Field(default=None,description='is patient married')]
    allergies:Optional[List[str]]=Field(max_length=5)# for true validation to contents inside list
    contact:Dict[str,str]



def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("inserted")

patient_info={'name':'nitish','age':30,'weight':64.4,'email':'abc@gmail.com','allergies':['pollen','dust'],'contact':{'email':'abc@gmail.com'}}
p1=Patient(**patient_info) #automatically validate your data
insert_patient_data(p1)