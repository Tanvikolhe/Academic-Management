from pydantic import BaseModel

class LoginRequest(BaseModel):
    email : str
    password : str
    role: str

class CreateTeacherRequest(BaseModel):
    name: str
    email: str
    password: str

class UpdateTeacherRequest(BaseModel):
    name: str
    email: str
    password: str

class CreateStudentRequest(BaseModel):
    name: str
    email: str
    password: str

class UpdateStudentRequest(BaseModel):
    name: str
    email: str
    password: str