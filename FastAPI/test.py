
from pydantic import BaseModel

# Define Schema (BaseModel)
class Users(BaseModel):
    username: str
    password: str

class Students(BaseModel):
    name: str
    age: int
    course : str


# read _id from dict
# convert to string
# update string in dict
def format_student(student):
    student["id"] = str( student.pop("_id") )
    return student

format_student({"name": "John", "age": 20, "course": "Math"})