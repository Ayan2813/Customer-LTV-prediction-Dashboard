from flask import Flask, request, jsonify, render_template, send_file
import pandas as pd
import joblib
from fpdf import FPDF
import os

app = Flask(__name__)

# Load model
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(base_dir, "models", "ltv_model.pkl")
model = joblib.load(model_path)


# ✅ Home Page
@app.route("/")
def home():
    return render_template("index.html")


# ✅ Prediction Route
@app.route("/predict", methods=["POST"])
def predict():
    customer_name = request.form['customer_name']
    total_orders = float(request.form["total_orders"])
    avg_order_value = float(request.form["avg_order_value"])
    recency_days = float(request.form["recency_days"])
    site_visits = float(request.form["site_visits"])
    support_tickets = float(request.form["support_tickets"])

    monetary = total_orders * avg_order_value
    frequency = total_orders
    recency = recency_days

    prediction = model.predict([[recency, frequency, monetary]])[0]
    ltv = round(prediction, 2)

    if ltv > 50000:
        segment = "Gold 🥇"
    elif ltv > 20000:
        segment = "Silver 🥈"
    else:
        segment = "Bronze 🥉"

    return render_template(
        "result.html",
        ltv=ltv,
        segment=segment,
        monetary=round(monetary,2),
        frequency=frequency,
        recency=recency,
        customer_name = customer_name
    )


# ✅ Download PDF Route
@app.route("/download_report", methods=["POST"])
def download_report():
    customer_name = request.form["customer_name"]   # ✅ Get name
    ltv = request.form["ltv"]
    segment = request.form["segment"]
    recency = request.form["recency"]
    frequency = request.form["frequency"]
    monetary = request.form["monetary"]

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", "B", 16)
    pdf.cell(200, 10, txt="Customer LTV Report", ln=1, align="C")

    pdf.set_font("Arial", size=12)
    pdf.ln(8)

    pdf.cell(200, 8, txt=f"Customer Name: {customer_name}", ln=1)  # ✅ Add in PDF
    pdf.cell(200, 8, txt=f"Predicted LTV: ₹{ltv}", ln=1)
    pdf.cell(200, 8, txt=f"Customer Segment: {segment}", ln=1)

    pdf.ln(5)
    pdf.cell(200, 8, txt="RFM Inputs:", ln=1)
    pdf.cell(200, 8, txt=f"Recency (days since last order): {recency}", ln=1)
    pdf.cell(200, 8, txt=f"Frequency (total orders): {frequency}", ln=1)
    pdf.cell(200, 8, txt=f"Monetary (total spent): ₹{monetary}", ln=1)

    file_path = "customer_ltv_report.pdf"
    pdf.output(file_path)

    return send_file(file_path, as_attachment=True)
    


if __name__ == "__main__":
    app.run(debug=True)
