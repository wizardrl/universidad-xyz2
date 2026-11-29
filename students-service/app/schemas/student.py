import uuid

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class StudentBase(BaseModel):
    codigo: str = Field(min_length=1, max_length=20)
    nombres: str = Field(min_length=1, max_length=100)
    apellidos: str = Field(min_length=1, max_length=100)
    correo: EmailStr
    carrera: str = Field(min_length=1, max_length=100)


class StudentCreate(StudentBase):
    pass


class StudentUpdate(StudentBase):
    pass


class StudentResponse(StudentBase):
    id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)