<<<<<<< HEAD
from flask import Flask, render_template, request, redirect, session
import sqlite3
from flask_bcrypt import Bcrypt


app = Flask(__name__)
app.secret_key = "your_secret_key"
bcrypt = Bcrypt(app)

# DB setup
def init_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return "Home route works"

# Signup Page
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        hashed = bcrypt.generate_password_hash(password).decode('utf-8')

        conn = sqlite3.connect("students.db")
        cur = conn.cursor()

        try:
            cur.execute("INSERT INTO users(name, email, password) VALUES(?,?,?)",
                        (name, email, hashed))
            conn.commit()
        except:
            return "User already exists!"

        conn.close()
        return redirect("/login")

    return render_template("signup.html")

# login
@app.route("/student/login", methods=["GET", "POST"])
def student_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("student.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM students WHERE email = ?", (email,))
        student = cur.fetchone()
        conn.close()

        # 🔍 QUICK DEBUG START
        print("Entered email:", email)
        print("Entered password:", password)
        print("Fetched student row:", student)
        if student:
            print("Stored password hash:", student[6])
        # 🔍 QUICK DEBUG END

        if student and bcrypt.check_password_hash(student[6], password):
            session["student_id"] = student[0]
            return redirect("/student/dashboard")

        return "Invalid credentials"

    return render_template("student_login.html")


@app.route("/student/dashboard")
def student_dashboard():
    if "student_id" not in session:
        return redirect("/student/login")

    student_id = session["student_id"]

    conn = sqlite3.connect("student.db")
    cur = conn.cursor()

    # Student info
    cur.execute("""
        SELECT name, roll_no, course, semester
        FROM students WHERE id = ?
    """, (student_id,))
    student = cur.fetchone()

    # Marks
    cur.execute("""
        SELECT subject, marks
        FROM marks WHERE student_id = ?
    """, (student_id,))
    marks = cur.fetchall()

    # Attendance
    cur.execute("""
        SELECT total_classes, attended_classes
        FROM attendance WHERE student_id = ?
    """, (student_id,))
    attendance = cur.fetchone()

    conn.close()

    return render_template(
        "student_dashboard.html",
        student=student,
        marks=marks,
        attendance=attendance
    )


# Admin login page
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # TEMPORARY admin credentials (we'll move to DB later)
        if email == "admin@college.com" and password == "admin123":
            session["admin"] = True
            return redirect("/admin/dashboard")
        else:
            return "Invalid admin credentials"

    return render_template("admin_login.html")

# Admin dashboard 
@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect("/admin/login")
    return render_template("admin_dashboard.html")

@app.route("/admin/create-student", methods=["GET", "POST"])
def create_student():
    if request.method == "POST":
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        email = request.form["email"]
        course = request.form["course"]
        semester = request.form["semester"]
        password = request.form["password"]

        hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

        conn = sqlite3.connect("student.db")
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO students
            (name, roll_no, email, course, semester, password)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, roll_no, email, course, semester, hashed_pw))

        conn.commit()
        conn.close()

        return redirect("/admin/dashboard")

    return render_template("create_student.html")

@app.route("/routes")
def show_routes():
    return "<br>".join([str(r) for r in app.url_map.iter_rules()])


# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
=======
from flask import Flask, render_template, request, redirect, session
import sqlite3
from flask_bcrypt import Bcrypt

import pickle

model = pickle.load(open("student_model.pkl", "rb"))


app = Flask(__name__)
app.secret_key = "your_secret_key"
bcrypt = Bcrypt(app)

# DB setup
def init_db():
    conn = sqlite3.connect("students.db")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def home():
    return "Home route works"

# Signup Page
@app.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        hashed = bcrypt.generate_password_hash(password).decode('utf-8')

        conn = sqlite3.connect("students.db")
        cur = conn.cursor()

        try:
            cur.execute("INSERT INTO users(name, email, password) VALUES(?,?,?)",
                        (name, email, hashed))
            conn.commit()
        except:
            return "User already exists!"

        conn.close()
        return redirect("/login")

    return render_template("signup.html")

# login
@app.route("/student/login", methods=["GET", "POST"])
def student_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("student.db")
        cur = conn.cursor()
        cur.execute("SELECT * FROM students WHERE email = ?", (email,))
        student = cur.fetchone()
        conn.close()

        # 🔍 QUICK DEBUG START
        print("Entered email:", email)
        print("Entered password:", password)
        print("Fetched student row:", student)
        if student:
            print("Stored password hash:", student[6])
        # 🔍 QUICK DEBUG END

        if student and bcrypt.check_password_hash(student[6], password):
            session["student_id"] = student[0]
            return redirect("/student/dashboard")

        return "Invalid credentials"

    return render_template("student_login.html")


@app.route("/student/dashboard")
def student_dashboard():
    if "student_id" not in session:
        return redirect("/student/login")

    student_id = session["student_id"]

    conn = sqlite3.connect("student.db")
    cur = conn.cursor()

    # Student info
    cur.execute("""
        SELECT name, roll_no, course, semester
        FROM students WHERE id = ?
    """, (student_id,))
    student = cur.fetchone()

    # Marks
    cur.execute("""
        SELECT subject, marks
        FROM marks WHERE student_id = ?
    """, (student_id,))
    marks = cur.fetchall()

    # Attendance
    cur.execute("""
        SELECT total_classes, attended_classes
        FROM attendance WHERE student_id = ?
    """, (student_id,))
    attendance = cur.fetchone()

    conn.close()

    # ================= ML PREDICTION LOGIC =================

    # Average marks
    avg_marks = sum([m[1] for m in marks]) / len(marks) if marks else 0

    # Attendance percentage
    attendance_pct = (
        (attendance[1] * 100) / attendance[0]
        if attendance else 0
    )

    semester = student[3]

    # ML prediction
    prediction = model.predict([[avg_marks, attendance_pct, semester]])[0]

    status = "Safe" if prediction == 1 else "At Risk"

    # ======================================================

    return render_template(
        "student_dashboard.html",
        student=student,
        marks=marks,
        attendance=attendance,
        avg_marks=avg_marks,
        attendance_pct=attendance_pct,
        status=status
    )



# Admin login page
@app.route("/admin/login", methods=["GET", "POST"])
def admin_login():
    if request.method == "POST":
        email = request.form["email"]
        password = request.form["password"]

        # TEMPORARY admin credentials (we'll move to DB later)
        if email == "admin@college.com" and password == "admin123":
            session["admin"] = True
            return redirect("/admin/dashboard")
        else:
            return "Invalid admin credentials"

    return render_template("admin_login.html")

# Admin dashboard 
@app.route("/admin/dashboard")
def admin_dashboard():
    if not session.get("admin"):
        return redirect("/admin/login")
    return render_template("admin_dashboard.html")

@app.route("/admin/create-student", methods=["GET", "POST"])
def create_student():
    if request.method == "POST":
        name = request.form["name"]
        roll_no = request.form["roll_no"]
        email = request.form["email"]
        course = request.form["course"]
        semester = request.form["semester"]
        password = request.form["password"]

        hashed_pw = bcrypt.generate_password_hash(password).decode("utf-8")

        conn = sqlite3.connect("student.db")
        cur = conn.cursor()

        cur.execute("""
            INSERT INTO students
            (name, roll_no, email, course, semester, password)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, roll_no, email, course, semester, hashed_pw))

        conn.commit()
        conn.close()

        return redirect("/admin/dashboard")

    return render_template("create_student.html")

@app.route("/routes")
def show_routes():
    return "<br>".join([str(r) for r in app.url_map.iter_rules()])


# Logout
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

if __name__ == "__main__":
    app.run(debug=True)
>>>>>>> 0e2d540 (initial commit)
