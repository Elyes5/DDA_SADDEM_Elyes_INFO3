from flask import Flask,jsonify, request, abort

# Instanciate the Flask app
app =  Flask(__name__)

# List of students
students= [
    {"id":1,"name":"John","age":24},
    {"id":2,"name":"Michel","age":35},
]

@app.route('/', methods=['GET'])
def home():
    return 'Welcome the API of students management !'
# Define a REST GET endpoint to list all the students
@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students)

@app.route('/students/<int:id>', methods=['GET'])
def get_student(id):
    # Loop over all of the students
    student = next((s for s in students if s['id'] == id), None)
    # Student exists
    if student :
        return jsonify(student)
    else:
        # If no student matches the id, return a 404 error
        abort(404, description=f"Student with id {id} not found")

# Defining a REST POST endpoint to get the students
@app.route('/students', methods=['POST'])
def create_student():
    # Get the student
    new_student = request.get_json()
    # Create the student ID
    new_student["id"] = students[len(students) -1]['id'] + 1
    students.append(new_student)

    return jsonify(new_student), 201

# Defining a REST PUT endpoint to get the students
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    # Getting the request body
    student = request.get_json()
    name = student.get('name')
    age = student.get('age')
    # Editing the current user name and age if the id matches
    for i in range(0,len(students)):
        if students[i]['id'] == id:
            students[i]['name'] = name
            students[i]['age'] = age
            return jsonify(student)
    # If no student matches the id, return a 404 error
    abort(404, description=f"Student with id {id} not found")


# Defining a REST DELETE endpoint to get the students
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    # Define the delete index
    index = None
    for i in range(0,len(students)):
        if int(students[i]['id']) == id:
            index = i
            if index is not None:
                deleted_student = students.pop(index)
                return jsonify(deleted_student)

    abort(404, description=f"Student with id {id} not found")

# Activate debug mode to see the errors and update automatically the server
if __name__ == '__main__':
    app.run(debug=True)