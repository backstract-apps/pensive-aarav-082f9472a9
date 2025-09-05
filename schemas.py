from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Departments(BaseModel):
    name: str


class ReadDepartments(BaseModel):
    name: str
    class Config:
        from_attributes = True




class PutDepartmentsDepartmentId(BaseModel):
    department_id: Optional[int]=None
    name: Optional[str]=None

    class Config:
        from_attributes = True



class PostDepartments(BaseModel):
    name: Optional[str]=None

    class Config:
        from_attributes = True

