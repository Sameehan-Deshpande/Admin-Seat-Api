from pydantic import BaseModel, Field,ConfigDict
from enum import Enum
from datetime import datetime



class Category(str,Enum):

    COMEDY="comedy"
    MUSIC="music"
    WORKSHOP="workshop"
    SPORTS="sports"

class BookingCreate(BaseModel):
    event_id:int
    customer_id:int

class BookingRead(BookingCreate):
    ticket_id:int
    attendee_name:str
    booked_at:datetime
    cancelled:bool|None=None
    model_config=ConfigDict(from_attributes=True)

class AdminCreate(BaseModel):
    admin_name:str=Field(min_length=2)
    phone_number:int=Field(ge=1000000000,le=9999999999)
    admin_password:str=Field(min_length=6)

class AdminLogin(BaseModel):
    phone_number:int=Field(ge=1000000000,le=9999999999)
    admin_password:str=Field(min_length=6)

class AdminAuthRead(BaseModel):
    id:int
    admin_name:str
    phone_number:int
    role:str = "admin"
    model_config=ConfigDict(from_attributes=True)

class EventCreate(BaseModel):
    title:str=Field(min_length=2)
    venue:str=Field(min_length=2)
    time:datetime
    category:Category
    total_seats:int=Field(ge=0)

class EventRead(EventCreate):
    id:int
    available_seats:int
    tickets:list[BookingRead]
    model_config=ConfigDict(from_attributes=True)

class MemberAuthRead(BaseModel):
    id:int
    attendee_name:str
    phone_number:int
    role:str
    model_config=ConfigDict(from_attributes=True)

class Token(BaseModel):
    access_token:str
    token_type:str ="bearer"

class EventUpdate(BaseModel):
    title:str|None=None
    venue:str|None=None
    time:datetime|None=None
    category:Category|None=None
    total_seats:int|None=None

class MemberRead(BaseModel):
    id:int
    attendee_name:str=Field(min_length=2)
    time:datetime
    phone_number:int=Field(ge=1_000_000_000, le=9_999_999_999)    
    model_config=ConfigDict(from_attributes=True)