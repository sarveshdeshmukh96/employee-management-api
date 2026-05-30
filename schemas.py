from pydantic import BaseModel


class Employee(BaseModel):
    name: str
    email: str
    salary: float
    designation: str


class UserRegister(BaseModel):
    username: str
    password: str


class UserLogin(BaseModel):
    username: str
    password: str