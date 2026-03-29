from beanie import Document
from pydantic import Field, EmailStr
from datetime import datetime
from typing import Optional


class Pradhan(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="pradhans"
class UpPradhan(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="uppradhans"
class Secretary(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="secretarys"
class Lekhpal(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="sekhpals"
class RojgarSewak(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="rojgarsewaks"
class HealthWorker(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="healthworkers"
class AngadWadi(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="angadwadis"
class WardMember(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="wardmembers"
class Volunteer(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="volunteers"
class Villager(Document):
    name:str=Field(...)
    parent_name:str=Field(...)
    phone_number:str=Field(...)
    email:EmailStr=Field(...)
    created_at:datetime=Field(default_factory=datetime.utcnow)
    updated_at:datetime=Field(default_factory=datetime.utcnow)

    class Settings:
        name="villagers"



