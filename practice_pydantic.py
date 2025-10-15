from pydantic import BaseModel,Field,field_validator,model_validator,computed_field
from typing import List,Annotated,Optional
from datetime import date
class Book(BaseModel):
    title:str
    author:str
    year:int
    isbn:Annotated[str,Field(...,len=13,)]
    genres:List[str]
    rating:Annotated[Optional[float],Field(lt=5.0,gt=0.0)]

    @field_validator('isbn')
    @classmethod
    def isbn_length(cls,value):
        if(len(value)!=13):
            raise ValueError("not expected")
        return value
    
    @model_validator(mode='after')
    @classmethod
    def book_year(cls,model):
        if model.year<1950 and model.rating>4.0:
            raise ValueError("nope")
        return model
    
    @computed_field
    @property
    def age(self)->int:
        return date.today().year-self.year
    

def register_book(book:Book):
    print(book.title)
    print(book.author)
    print(book.age)

book_info= {
    'title': 'Harry Potter',
    'author': 'JK',
    'year': 1960,
    'isbn': 'abcdefgijklmn',
    'genres': ['fiction', 'fantasy'],
    'rating': 4.5
}
b=Book(**book_info)
register_book(b)