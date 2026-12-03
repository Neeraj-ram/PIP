###Convert Python Dictionary into JSON
import json

student = {
    "name": "Mahesh",
    "age": 23,
    "city": "Hyderabad"
}

data = json.dumps(student)

print(data)
print(type(data))


###Convert JSON into Python Dictionary
import json

data = '{"name": "Mahesh", "age": 23}'

student = json.loads(data)

print(student)
print(student["name"])
print(type(student))

###Write JSON Data into a File
import json

student = {
    "name": "Mahesh",
    "age": 23,
    "course": "Python"
}

with open("student.json", "w") as file:
    json.dump(student, file, indent=4)

print("JSON file created successfully")

###Read JSON Data from a File
import json

with open("student.json", "r") as file:
    student = json.load(file)

print(student)
print("Name:", student["name"])
print("Course:", student["course"])
