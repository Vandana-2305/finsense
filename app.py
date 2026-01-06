from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

app.secret_key = "loanlens_secret_key"


# -------------------------------------------------
# 1️⃣ LOGIN PAGE (ENTRY POINT)
# -------------------------------------------------
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username and password:   # demo login
            session["user"] = username
            return redirect(url_for("home"))

    return render_template("login.html")


# -------------------------------------------------
# 2️⃣ HOME PAGE (PROTECTED)
# -------------------------------------------------
@app.route("/home")
def home():
    if "user" not in session:
        return redirect(url_for("login"))

    return render_template("index.html")


# -------------------------------------------------
# 3️⃣ PERSONAL DETAILS
# -------------------------------------------------
@app.route("/personal-details", methods=["GET", "POST"])
def personal_details():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        session["age"] = int(request.form.get("age", 0))
        session["income"] = int(request.form.get("monthly_income", 0))
        session["credit_score"] = int(request.form.get("credit_score", 0))
        return redirect(url_for("loan_purpose"))

    return render_template("personal_details.html")


# -------------------------------------------------
# 4️⃣ LOAN PURPOSE SELECTION
# -------------------------------------------------
@app.route("/loan-purpose", methods=["GET", "POST"])
def loan_purpose():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        loan_type = request.form.get("loan_type")
        print("DEBUG loan_type received:", loan_type)  # 🔍 DEBUG

        if not loan_type:
            # No selection made → reload page safely
            return render_template("loan_purpose.html")

        session["loan_type"] = loan_type

        if loan_type == "Education":
            return redirect(url_for("education_loan"))
        elif loan_type == "Home":
            return redirect(url_for("home_loan"))
        elif loan_type == "Personal":
            return redirect(url_for("personal_loan"))
        else:
            # Safety fallback (should never happen)
            return render_template("loan_purpose.html")

    return render_template("loan_purpose.html")

# -------------------------------------------------
# 5️⃣ EDUCATION LOAN
# -------------------------------------------------
@app.route("/education-loan", methods=["GET", "POST"])
def education_loan():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        session["loan_amount"] = int(request.form.get("loan_amount", 0))
        session["tenure"] = int(request.form.get("tenure", 1))
        session["co_income"] = int(request.form.get("guardian_income", 0))
        session["study_country"] = request.form.get("study_country")
        return redirect(url_for("existing_loan"))

    return render_template("education_loan.html")


# -------------------------------------------------
# 6️⃣ HOME LOAN
# -------------------------------------------------
@app.route("/home-loan", methods=["GET", "POST"])
def home_loan():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        session["loan_amount"] = int(request.form.get("loan_amount", 0))
        session["tenure"] = int(request.form.get("loan_tenure", 1))
        session["property_value"] = int(request.form.get("property_value", 0))
        session["down_payment"] = int(request.form.get("down_payment", 0))
        return redirect(url_for("existing_loan"))

    return render_template("home_loan.html")


# -------------------------------------------------
# 7️⃣ PERSONAL LOAN
# -------------------------------------------------
@app.route("/personal-loan", methods=["GET", "POST"])
def personal_loan():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        session["loan_amount"] = int(request.form.get("loan_amount", 0))
        session["tenure"] = int(request.form.get("loan_tenure", 1))
        session["employment_type"] = request.form.get("employment_type")
        return redirect(url_for("existing_loan"))

    return render_template("personal_loan.html")


# -------------------------------------------------
# 8️⃣ EXISTING LOAN CHECK
# -------------------------------------------------
@app.route("/existing-loan", methods=["GET", "POST"])
def existing_loan():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        has_existing = request.form.get("has_existing_loan")
        session["has_existing"] = has_existing

        if has_existing == "Yes":
            return redirect(url_for("old_loan_details"))
        else:
            return redirect(url_for("result"))

    return render_template("existing_loan_check.html")


# -------------------------------------------------
# 9️⃣ OLD LOAN DETAILS
# -------------------------------------------------
@app.route("/old-loan-details", methods=["GET", "POST"])
def old_loan_details():
    if "user" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        session["old_amount"] = int(request.form.get("old_loan_amount", 0))
        session["pending_amount"] = int(request.form.get("pending_amount", 0))
        session["old_interest"] = float(request.form.get("interest_rate", 0))
        session["pending_years"] = int(request.form.get("pending_years", 1))
        return redirect(url_for("result"))

    return render_template("old_loan_details.html")


# -------------------------------------------------
# 🔟 FINAL RESULT PAGE
# -------------------------------------------------
@app.route("/result")
def result():
    if "user" not in session:
        return redirect(url_for("login"))

    credit_score = session.get("credit_score", 0)
    loan_amount = session.get("loan_amount", 0)
    tenure = session.get("tenure", 1)

    risk = "Low"
    if credit_score < 600:
        risk = "High"
    elif credit_score < 700:
        risk = "Medium"

    new_interest = int(loan_amount * 0.1 * tenure)
    existing_interest = 0
    savings_percent = 0

    if session.get("has_existing") == "Yes":
        pending = session.get("pending_amount", 0)
        rate = session.get("old_interest", 0)
        years = session.get("pending_years", 1)

        existing_interest = int(pending * (rate / 100) * years)

        if existing_interest > 0:
            savings_percent = round(
                ((existing_interest - new_interest) / existing_interest) * 100, 2
            )

    return render_template(
        "result.html",
        risk=risk,
        new_interest=new_interest,
        existing_interest=existing_interest,
        savings_percent=savings_percent
    )


# -------------------------------------------------
# RUN APP
# -------------------------------------------------
if __name__ == "__main__":
    app.run(debug=True)
