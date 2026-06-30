from fastapi import FastAPI, Path
import json

app = FastAPI()
def load_data():
    with open('patient.json', 'r') as f:
        data = json.load(f)

    return data    



@app.get("/")
def hello():
    return {'message' : 'Patient Mangement System API. '}

@app.get("/about")
def about():
    return{'message': 'A Fully Functional API to manage Your Patient Rec:'}

@app.get('/view')
def view():
    data = load_data()

    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id):
    #load the all data.
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    print(data)
    return {'Patient not Found :'}

