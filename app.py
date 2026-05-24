from flask import Flask, render_template, request, redirect, session
from supabase import create_client
from postgrest.exceptions import APIError
import random
import os

app = Flask(__name__)
app.secret_key = "ecat_secret_key"

# ================= SUPABASE =================
SUPABASE_URL = os.environ.get("SUPABASE_URL", "https://gifdqlperonzfklqlfmf.supabase.co")
SUPABASE_KEY = (
    os.environ.get("SUPABASE_KEY")
    or os.environ.get("SUPABASE_PUBLIC_KEY")
    or os.environ.get("SUPABASE_ANON_KEY")
)
SUPABASE_SERVICE_ROLE_KEY = os.environ.get("SUPABASE_SERVICE_ROLE_KEY")

# Don't raise at import time in production; instead, attempt to create the client
# only if keys are present. If not present, keep `supabase` as None so the app
# can start and routes can return a helpful error message instead of crashing.
supabase = None
if SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY:
    try:
        supabase_key = SUPABASE_SERVICE_ROLE_KEY or SUPABASE_KEY
        supabase = create_client(SUPABASE_URL, supabase_key)
    except Exception as e:
        app.logger.warning("Failed to create Supabase client: %s", e)
        supabase = None
else:
    app.logger.warning(
        "Supabase keys not set. Set SUPABASE_KEY, SUPABASE_PUBLIC_KEY, SUPABASE_ANON_KEY, or SUPABASE_SERVICE_ROLE_KEY."
    )

# ================= HOME =================
@app.route("/")
def home():
    return render_template("index.html")

# ================= STUDENT REGISTER =================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        if supabase is None:
            return (
                "Server misconfigured: Supabase keys are not set. "
                "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
                500,
            )

        try:
            supabase.table("students").insert({
                "name": request.form["name"],
                "email": request.form["email"],
                "password": request.form["password"]
            }).execute()
        except APIError as error:
            message = str(error)
            return (
                "Registration failed. "
                "This usually means your Supabase table has row-level security enabled "
                "and the anon key cannot insert rows. "
                "Set SUPABASE_SERVICE_ROLE_KEY in your environment or add an insert policy "
                "for table 'students'. Error: " + message
            )

        return redirect("/login")

    return render_template("register.html")

# ================= STUDENT LOGIN =================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        if supabase is None:
            return (
                "Server misconfigured: Supabase keys are not set. "
                "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
                500,
            )

        email = request.form["email"]
        password = request.form["password"]

        user = supabase.table("students") \
            .select("*") \
            .eq("email", email) \
            .eq("password", password) \
            .execute().data

        if user:
            session["student"] = user[0]["name"]
            return redirect("/dashboard")

        return "Invalid Login"

    return render_template("login.html")

# ================= STUDENT DASHBOARD =================
@app.route("/dashboard")
def dashboard():

    if "student" not in session:
        return redirect("/login")

    return render_template("dashboard.html", name=session["student"])

# ================= RULES =================
@app.route("/rules")
def rules():

    if "student" not in session:
        return redirect("/login")

    return render_template("rules.html")

# ================= START TEST =================
@app.route("/test")
def test():

    if "student" not in session:
        return redirect("/login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    mcqs = supabase.table("mcqs").select("*").execute().data
    random.shuffle(mcqs)

    return render_template("test.html", mcqs=mcqs)

# ================= SUBMIT TEST =================
@app.route("/submit-test", methods=["POST"])
def submit_test():

    if "student" not in session:
        return redirect("/login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    mcqs = supabase.table("mcqs").select("*").execute().data

    correct = 0
    wrong = 0
    skipped = 0

    for q in mcqs:

        ans = request.form.get(str(q["id"]))

        if ans is None:
            skipped += 1
        else:
            # Extract the correct answer - handle both "B" and "Answer: B" formats
            correct_ans = q["answer"].strip()
            if ":" in correct_ans:
                # Format: "Answer: B" - extract the letter after the colon
                correct_ans = correct_ans.split(":")[-1].strip()
            
            if ans == correct_ans:
                correct += 1
            else:
                wrong += 1

    total = len(mcqs)
    percent = (correct / total * 100) if total > 0 else 0

    try:
        supabase.table("results").insert({
            "student_name": session["student"],
            "correct": correct,
            "wrong": wrong,
            "total": total,
            "percent": percent
        }).execute()
    except APIError as error:
        return (
            "Failed to save test results. "
            "The 'results' table may be missing required columns. "
            "Ensure the table has columns: id, student_name, correct, wrong, total, percent. "
            "Error: " + str(error)
        )

    return redirect("/report")

# ================= REPORT =================
@app.route("/report")
def report():

    if "student" not in session:
        return redirect("/login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    data = supabase.table("results") \
        .select("*") \
        .eq("student_name", session["student"]) \
        .execute().data

    return render_template("report.html", results=data)

# ================= LOGOUT =================
@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

# ================= ADMIN LOGIN =================
@app.route("/admin-login", methods=["GET", "POST"])
def admin_login():

    if request.method == "POST":

        if request.form["email"] == "admin@gmail.com" and request.form["password"] == "1234":
            session["admin"] = "admin"
            return redirect("/admin-dashboard")

        return "Invalid Admin Login"

    return render_template("admin_login.html")

# ================= ADMIN DASHBOARD =================
@app.route("/admin-dashboard")
def admin_dashboard():

    if "admin" not in session:
        return redirect("/admin-login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    mcqs = supabase.table("mcqs").select("*").execute().data

    return render_template("admin_dashboard.html", mcqs=mcqs)

# ================= ADMIN QUESTIONS =================
@app.route("/admin/questions")
def admin_questions():

    if "admin" not in session:
        return redirect("/admin-login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    mcqs = supabase.table("mcqs").select("*").execute().data

    return render_template("admin_questions.html", mcqs=mcqs)

# ================= ADMIN STUDENTS =================
@app.route("/admin/students")
def admin_students():

    if "admin" not in session:
        return redirect("/admin-login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    students = supabase.table("students").select("*").execute().data

    return render_template("admin_students.html", students=students)

# ================= ADMIN RESULTS =================
@app.route("/admin/results")
def admin_results():

    if "admin" not in session:
        return redirect("/admin-login")

    if supabase is None:
        return (
            "Server misconfigured: Supabase keys are not set. "
            "Set SUPABASE_KEY or SUPABASE_SERVICE_ROLE_KEY in your environment.",
            500,
        )

    results = supabase.table("results").select("*").execute().data

    return render_template("admin_results.html", results=results)

# ================= ADD MCQ =================
@app.route("/add-mcq", methods=["POST"])
def add_mcq():

    if "admin" not in session:
        return redirect("/admin-login")

    try:
        supabase.table("mcqs").insert({
            "question": request.form["question"],
            "option1": request.form["option1"],
            "option2": request.form["option2"],
            "option3": request.form["option3"],
            "option4": request.form["option4"],
            "answer": request.form["answer"]
        }).execute()
    except APIError as error:
        return (
            "Failed to add MCQ. "
            "The 'mcqs' table in Supabase may be missing required columns. "
            "Ensure the table has columns: id (primary key), question, option1, option2, option3, option4, answer. "
            "Error: " + str(error)
        )

    return redirect("/admin-dashboard")

# ================= DELETE MCQ =================
@app.route("/delete-mcq/<int:id>")
def delete_mcq(id):

    if "admin" not in session:
        return redirect("/admin-login")

    supabase.table("mcqs").delete().eq("id", id).execute()

    return redirect("/admin-dashboard")

# ================= RUN =================
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)