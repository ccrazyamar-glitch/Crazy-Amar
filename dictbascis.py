#dictionary bascis

student= {
    "name": "amar ray",
    "age": 21,
    "city": "bihar",
    "roll": 15,
    "name": "amit"
}

print(type(student))
print(student["name"])
print(student)
student["city"]= "Patna"
print(student)
student["age"]= "28"
print(student)
student["favsubject"]= "maths"
print(student)
student.pop("favsubject")
print(student)
print(student.keys())
print(student.values())
print(student.items())
