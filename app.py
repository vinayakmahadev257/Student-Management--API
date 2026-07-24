from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///students.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    course = db.Column(db.String(100), nullable=False)

with app.app_context():
    db.create_all()

@app.route("/")
def home():
    return "Welcome to Student Management API!"

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    student = Student(
        name=data["name"],
        age=data["age"],
        course=data["course"]
    )

    db.session.add(student)
    db.session.commit()

    return jsonify({"message": "Student added successfully!"}), 201
@app.route("/students", methods=["GET"])
def get_students():
    students = Student.query.all()

    output = []

    for student in students:
        output.append({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "course": student.course
        })

    return jsonify(output)

@app.route("/students/<int:id>", methods=["GET"])
def get_student(id):
    student = Student.query.get(id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    return jsonify({
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course
    })

@app.route("/students/<int:id>", methods=["PUT"])
def update_student(id):
    student = Student.query.get(id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    data = request.get_json()

    student.name = data["name"]
    student.age = data["age"]
    student.course = data["course"]

    db.session.commit()

    return jsonify({"message": "Student updated successfully!"})

@app.route("/students/<int:id>", methods=["DELETE"])
def delete_student(id):
    student = Student.query.get(id)

    if student is None:
        return jsonify({"message": "Student not found"}), 404

    db.session.delete(student)
    db.session.commit()

    return jsonify({"message": "Student deleted successfully!"})

if __name__ == "__main__":
    app.run(debug=True) 