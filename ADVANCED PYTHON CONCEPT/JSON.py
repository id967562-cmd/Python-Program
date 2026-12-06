#Converting python dictionary into JSON--Serialization
import json

student = {
    "name":"Sagar",
    "age":21,
    "course":"Python"
}

#Convert dictionary to JSON
data = json.dumps(student)

print(data)
print(type(data))

# Function	       Purpose
# json.dumps()	Python object → JSON string
# json.loads()	JSON string → Python object
# json.dump()	Python object → JSON file
# json.load()	JSON file → Python object

import json
student= {
    "name":"rohit",
    "Course":"BCA"
}
with open("student.json","w") as file:
    json.dump(student,file,indent=4)