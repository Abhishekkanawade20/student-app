
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# Temporary student records (no database)
students = [
    {"id": 1, "name": "Payal Ambre", "course": "Master of computer science "},
    {"id": 2, "name": "Amit Patil", "course": "Information Technology"},
    {"id": 3, "name": "Priya Shah", "course": "Electronics"}
]

@app.route("/")
def home():
    return render_template("index.html", students=students)

@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["name"]
    course = request.form["course"]

    new_id = max([s["id"] for s in students], default=0) + 1

    students.append({
        "id": new_id,
        "name": name,
        "course": course
    })

    return redirect("/")

@app.route("/delete/<int:student_id>")
def delete_student(student_id):
    students[:] = [
        s for s in students if s["id"] != student_id
    ]
    return redirect("/")

if __name__ == "__main__":
    app.run()
