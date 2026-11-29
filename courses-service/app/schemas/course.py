import uuid

from pydantic import BaseModel, ConfigDict, Field


class CourseBase(BaseModel):
    codigo: str = Field(min_length=1, max_length=20)
    nombre: str = Field(min_length=1, max_length=120)
    creditos: int = Field(gt=0)
    docente: str = Field(min_length=1, max_length=120)


class CourseCreate(CourseBase):
    pass


class CourseUpdate(CourseBase):
    pass


class CourseResponse(CourseBase):
    id: uuid.UUID

    model_config = ConfigDict(from_attributes=True)