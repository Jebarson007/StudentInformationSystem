from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)
students = [
    {"name": "John", "regno": "101", "cgpa": "8.5"},
    {"name": "Arun", "regno": "102", "cgpa": "9.5"},
]


@app.get("/")
def home():
    return render_template("index.html", students=students)


@app.post("/addStudent")
def save():
    student = {field: request.form[field].strip()
               for field in ("name", "regno", "cgpa")}
    students.append(student)
    return redirect(url_for("home"))


@app.post("/delete/<regno>")
def delete(regno):
    students[:] = [student for student in students if student["regno"] != regno]
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run()
