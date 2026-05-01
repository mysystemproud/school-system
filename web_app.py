from flask import Flask, render_template, request, redirect, url_for
import json

app = Flask(__name__)

USERNAME = "admin"
PASSWORD = "1234"

DATA_FILE = "schools.json"

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == USERNAME and password == PASSWORD:
        return redirect(url_for("dashboard"))
    else:
        return "Invalid login. Try again."
    
@app.route('/dashboard')
def dashboard():
    return render_template("dashboard.html")

@app.route('/students')
def students():
    try:
        with open(DATA_FILE, "r") as file:
            students = json.load(file)

    except:
        students = []

    return render_template("students.html", students=students)

@app.route('/add_student', methods=['POST'])
def add_student():
    name = request.form.get("name")
    age = request.form.get("age")
    student_class = request.form.get("class")

    new_student = {
        "name": name,
        "age": age,
        "class": student_class,
    }

    try:
        with open(DATA_FILE, "r") as file:
            students = json.load(file)
    except:
        students = []

    students.append(new_student)

    with open(DATA_FILE, "w") as file:
        json.dump(students, file)

    return redirect(url_for("students"))

if __name__ == '__main__':
    app.run(debug=True)