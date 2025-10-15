from flask import redirect, url_for
from flask import Flask, render_template, request
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# Mock database (for demo)
sales_data = [
    {"month": "January", "sales": 1200},
    {"month": "February", "sales": 1500},
    {"month": "March", "sales": 1800},
]

month_to_num = {
    "january": 1, "february": 2, "march": 3,
    "april": 4, "may": 5, "june": 6,
    "july": 7, "august": 8, "september": 9,
    "october": 10, "november": 11, "december": 12
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add_sales", methods=["POST"])
def add_sales():
    month = request.form["month"].strip().lower()
    sales = float(request.form["sales"])

    if month in month_to_num:
        sales_data.append({"month": month.capitalize(), "sales": sales})
        return redirect(url_for('dashboard'))  # Redirect instead of calling function
    else:
        return render_template("dashboard.html", error="Invalid month entered!", data=sales_data)

@app.route("/dashboard")
def dashboard():
    months = [d["month"] for d in sales_data]
    sales = [d["sales"] for d in sales_data]

    X = np.array([month_to_num[m.lower()] for m in months]).reshape(-1, 1)
    y = np.array(sales)

    model = LinearRegression()
    model.fit(X, y)

    next_month = max([month_to_num[m.lower()] for m in months]) + 1
    if next_month > 12:
        next_month = 1

    forecast = int(model.predict(np.array([[next_month]]))[0])

    # Simple recommendations
    last_sales = sales[-1]
    if last_sales > 2500:
        recommendation = "Product B is selling well!"
    elif last_sales > 1500:
        recommendation = "Sales are improving — keep your strategy!"
    else:
        recommendation = "Try promotions to boost your sales next month."

    # ✅ Fixed variable names to match dashboard.html
    return render_template("dashboard.html",
                           prediction=forecast,
                           recommendation=recommendation,
                           months=months,
                           sales=sales)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))  # Use Render's assigned port or 5000 locally
    app.run(host="0.0.0.0", port=port)
