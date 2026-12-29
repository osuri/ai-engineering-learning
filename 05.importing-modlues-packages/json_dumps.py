import json

employee = {
    "name": "Ravi",
    "age": 30,
    "role": "Developer"
}

json_data = json.dumps(employee)

print(json_data)