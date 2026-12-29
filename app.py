
from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "student-management-secret-key"

# Temporary student records (no database)
students = [
    {
        "id": 1,
        "name": "Payal Ambre",
        "email": "payal@example.com",
        "phone": "9876543210",
        "course": "Computer Science",
        "department": "Computer",
        "year": "Final Year",
        "date": "2026-06-15",
        "status": "Active"
    },
    {
        "id": 2,
        "name": "Amit Patil",
        "email": "amit@example.com",
        "phone": "9876543211",
        "course": "Information Technology",
        "department": "IT",
        "year": "Second Year",
        "date": "2026-07-10",
        "status": "Active"
    },
    {
        "id": 3,
        "name": "Priya Shah",
        "email": "priya@example.com",
        "phone": "9876543212",
        "course": "Electronics",
        "department": "Electronics",
        "year": "First Year",
        "date": "2026-08-01",
        "status": "Inactive"
    }
]


@app.route("/")
def home():

    search = request.args.get("search", "").strip().lower()

    filtered_students = students

    if search:
        filtered_students = [
            s for s in students
            if search in s["name"].lower()
            or search in s["email"].lower()
            or search in s["course"].lower()
        ]

    total_students = len(students)

    active_students = len([
        s for s in students if s["status"] == "Active"
    ])

    inactive_students = len([
        s for s in students if s["status"] == "Inactive"
    ])

    return render_template(
        "index.html",
        students=filtered_students,
        total_students=total_students,
        active_students=active_students,
        inactive_students=inactive_students,
        search=search
    )


@app.route("/add", methods=["POST"])
def add_student():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    course = request.form.get("course", "").strip()
    department = request.form.get("department", "").strip()
    year = request.form.get("year", "").strip()
    date = request.form.get("date", "")
    status = request.form.get("status", "Active")

    if not all([name, email, phone, course, department, year, date]):
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("home"))

    if status not in ["Active", "Inactive"]:
        flash("Invalid student status.", "error")
        return redirect(url_for("home"))

    new_id = max([s["id"] for s in students], default=0) + 1

    students.append({
        "id": new_id,
        "name": name,
        "email": email,
        "phone": phone,
        "course": course,
        "department": department,
        "year": year,
        "date": date,
        "status": status
    })

    flash("Student added successfully!", "success")

    return redirect(url_for("home"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    students[:] = [
        s for s in students if s["id"] != student_id
    ]

    flash("Student record deleted successfully!", "success")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)

from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "student-management-secret-key"

# Temporary student records (no database)
students = [
    {
        "id": 1,
        "name": "Payal Ambre",
        "email": "payal@example.com",
        "phone": "9876543210",
        "course": "Computer Science",
        "department": "Computer",
        "year": "Final Year",
        "date": "2026-06-15",
        "status": "Active"
    },
    {
        "id": 2,
        "name": "Amit Patil",
        "email": "amit@example.com",
        "phone": "9876543211",
        "course": "Information Technology",
        "department": "IT",
        "year": "Second Year",
        "date": "2026-07-10",
        "status": "Active"
    },
    {
        "id": 3,
        "name": "Priya Shah",
        "email": "priya@example.com",
        "phone": "9876543212",
        "course": "Electronics",
        "department": "Electronics",
        "year": "First Year",
        "date": "2026-08-01",
        "status": "Inactive"
    }
]


@app.route("/")
def home():

    search = request.args.get("search", "").strip().lower()

    filtered_students = students

    if search:
        filtered_students = [
            s for s in students
            if search in s["name"].lower()
            or search in s["email"].lower()
            or search in s["course"].lower()
        ]

    total_students = len(students)

    active_students = len([
        s for s in students if s["status"] == "Active"
    ])

    inactive_students = len([
        s for s in students if s["status"] == "Inactive"
    ])

    return render_template(
        "index.html",
        students=filtered_students,
        total_students=total_students,
        active_students=active_students,
        inactive_students=inactive_students,
        search=search
    )


@app.route("/add", methods=["POST"])
def add_student():

    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    phone = request.form.get("phone", "").strip()
    course = request.form.get("course", "").strip()
    department = request.form.get("department", "").strip()
    year = request.form.get("year", "").strip()
    date = request.form.get("date", "")
    status = request.form.get("status", "Active")

    if not all([name, email, phone, course, department, year, date]):
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("home"))

    if status not in ["Active", "Inactive"]:
        flash("Invalid student status.", "error")
        return redirect(url_for("home"))

    new_id = max([s["id"] for s in students], default=0) + 1

    students.append({
        "id": new_id,
        "name": name,
        "email": email,
        "phone": phone,
        "course": course,
        "department": department,
        "year": year,
        "date": date,
        "status": status
    })

    flash("Student added successfully!", "success")

    return redirect(url_for("home"))


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):

    students[:] = [
        s for s in students if s["id"] != student_id
    ]

    flash("Student record deleted successfully!", "success")

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
