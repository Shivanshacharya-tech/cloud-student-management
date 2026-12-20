
from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database configuration
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///students.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


# Student database model
class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    course = db.Column(db.String(100), nullable=False)


# Home page
@app.route("/")
def home():
    students = Student.query.all()
    return render_template("index.html", students=students)


# Add student
@app.route("/add", methods=["POST"])
def add_student():
    student = Student(
        name=request.form["name"],
        email=request.form["email"],
        course=request.form["course"]
    )

    db.session.add(student)
    db.session.commit()

    return redirect(url_for("home"))


# Delete student
@app.route("/delete/<int:id>")
def delete_student(id):
    student = db.session.get(Student, id)

    if student:
        db.session.delete(student)
        db.session.commit()

    return redirect(url_for("home"))


# Edit student
@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit_student(id):
    student = db.session.get(Student, id)

    if not student:
        return "Student not found", 404

    if request.method == "POST":
        student.name = request.form["name"]
        student.email = request.form["email"]
        student.course = request.form["course"]

        db.session.commit()
        return redirect(url_for("home"))

    return render_template("edit.html", student=student)


# Create database tables
with app.app_context():
    db.create_all()


if __name__ == "__main__":
    app.run(debug=True)
