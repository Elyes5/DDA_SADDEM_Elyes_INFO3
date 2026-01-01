from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# docker run -d --name my_postgres_container -e POSTGRES_USER=myuser -e POSTGRES_PASSWORD=mypassword -e POSTGRES_DB=mydb -p 5555:5432 postgres:15
# OR docker compose up
# Replace with your actual credentials and database name (for instance here port : 5555 and credentials are postgres/postgres and database is postgres
# '<database_type>://<user>:<pass>@localhost:<port>/<db>'
app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:postgres@localhost:5555/postgres'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Create the model with the students
class Student(db.Model):
    __tablename__ = 'students'
    # 3 fields : id, name and age
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(80), nullable=False)
    age = db.Column(db.Integer, nullable=False)

    def __repr__(self):
        return f"<Student {self.name}>"
with app.app_context():
    db.create_all()
# Create the routes for the different CRUDs
# GET route to get all the students
# Curl : curl -X GET http://localhost:5000/students
@app.route('/students', methods=['GET'])
def get_students():
    # ORM usage to get all the users
    students = Student.query.all()
    # Return users in JSON format
    return jsonify([{"id": s.id, "name": s.name, "age": s.age} for s in students])

# POST route to create a student
# Curl : curl -X POST http://localhost:5000/students -H "Content-Type: application/json" -d "{\"id\":3,\"name\":\"Sarah\",\"age\":22}"
@app.route('/students', methods=['POST'])
def add_student():
    # Get the data from the request
    data = request.get_json()
    # Verify if the fields were referenced
    if data is None or data.get('name') is None or data.get('age') is None:
        return jsonify({'message': 'Missing data'}), 400
    new_student = Student(name=data['name'], age=data['age'])
    # Add the student to the database
    db.session.add(new_student)
    # Commit the transaction
    db.session.commit()
    # Return 201 indicating that the user was inserted perfectly
    return jsonify({"message": "Student added!"}), 201

# PUT route to create a student
# Curl : curl -X PUT http://localhost:5000/students/1 -H "Content-Type: application/json" -d "{\"id\":3,\"name\":\"Jane\",\"age\":35}"
@app.route('/students/<int:id>', methods=['PUT'])
def update_student(id):
    # Get the student that has to be updated
    student = Student.query.get(id)
    # Check whether the student exists or not
    if not student:
        return jsonify({'message': f'Student with id {id} not found'}), 404
    # Get the new data related to the student
    data = request.get_json()
    # Update name and age according to their existence
    if data.get('name'):
        student.name = data['name']
    if data.get('age'):
        student.age = data['age']
    # Commit the transaction
    db.session.commit()
    # return the updated student
    return jsonify({"message": "Student updated!", "student": {"id": student.id, "name": student.name, "age": student.age}}), 200

# DELETE route to delete a student
# Curl : curl -X DELETE http://localhost:5000/students/1
@app.route('/students/<int:id>', methods=['DELETE'])
def delete_student(id):
    # Get the student to delete using the id
    student = Student.query.get(id)
    # If the student does not exist return an error
    if not student:
        return jsonify({'message': f'Student with id {id} not found'}), 404
    # Delete the student
    db.session.delete(student)
    # Commit the deletion transaction
    db.session.commit()
    # Return the result
    return jsonify({"message": f"Student with id {id} deleted"}), 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database tables created successfully!")
    app.run(debug=True)
