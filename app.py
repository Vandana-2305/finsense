from flask import Flask, render_template, request

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/loan-purpose", methods=["GET", "POST"])
def loan_purpose():
    return render_template("loan_purpose.html")

@app.route("/select-loan", methods=["GET", "POST"])
def select_loan():
    return render_template("select_loan.html")

@app.route("/personal-details", methods=["GET", "POST"])
def personal_details():
    return render_template("personal_details.html")

@app.route("/existing-loan", methods=["GET", "POST"])
def existing_loan():
    return render_template("existing_loan.html")

# 🔥 DYNAMIC RECOMMENDATION
@app.route("/recommendation", methods=["POST"])
def recommendation():

    # -------- Personal Details --------
    age = int(request.form.get("age", 0))
    income = int(request.form.get("monthly_income", 0))
    expenses = int(request.form.get("monthly_expenses", 0))
    credit_score = int(request.form.get("credit_score", 0))
    loan_amount = int(request.form.get("loan_amount", 0))
    tenure = int(request.form.get("loan_tenure", 1))

    # -------- Existing Loan --------
    has_existing = request.form.get("has_existing_loan")

    existing_interest = 0
    new_interest = 0
    savings_percent = 0

    # -------- Risk Analysis --------
    risk = "Low"

    if credit_score < 600 or expenses > income * 0.6:
        risk = "High"
    elif credit_score < 700 or expenses > income * 0.4:
        risk = "Medium"

    # -------- Interest Calculation (Approx) --------
    new_interest = int(loan_amount * 0.1 * tenure)

    if has_existing == "Yes":
        existing_rate = float(request.form.get("existing_interest_rate", 0))
        pending_amount = int(request.form.get("pending_amount", 0))
        remaining_years = int(request.form.get("remaining_tenure", 1))

        existing_interest = int(pending_amount * (existing_rate / 100) * remaining_years)

        if existing_interest > 0:
            savings_percent = round(
                ((existing_interest - new_interest) / existing_interest) * 100, 2
            )

    return render_template(
        "recommendation.html",
        risk=risk,
        income=income,
        expenses=expenses,
        credit_score=credit_score,
        existing_interest=existing_interest,
        new_interest=new_interest,
        savings_percent=savings_percent,
        has_existing=has_existing
    )

@app.route("/result")
def result():
    return render_template("result.html")

if __name__ == "__main__":
    app.run(debug=True)
