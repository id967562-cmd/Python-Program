from pydantic import BaseModel,Field

class Student(BaseModel):
    name: str
    age: int = Field(ge=18,le=30)
    email:str | None=None

student = Student( 
    name="Sagar",
    age=21
)

print(student.name)
print(student.age)
data = student.model_dump()


print(data)
print(type(data))

data = student.model_dump_json()
print(data)