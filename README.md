# Customer LTV Prediction Dashboard

A Machine Learning powered Flask web application that predicts **Customer Lifetime Value (LTV)** using **RFM (Recency, Frequency, Monetary) analysis** and classifies users into **Gold, Silver, Bronze segments**.

Helps businesses identify high–value customers and personalize marketing.

---

## Features

1. Predict Customer Lifetime Value  
2. Classify customers into segments  
3. Modern UI (Blue & White theme)  
4. Chart.js Pie Chart visualization  
5. Auto–generated PDF customer report  
6. Flask backend + Pickle ML model  
7. Clean user–friendly form input  
8. Deployed ML pipeline & front-end

---

## RFM Model Inputs

| Feature | Meaning |
|--------|--------|
| Recency | Days since last order |
| Frequency | Total orders |
| Monetary | Total spend (Order value × Orders) |
| Site Visits | Customer engagement metric |
| Support Tickets | Customer service interaction |

---

## Segmentation Logic

| Segment | LTV Range | Meaning |
|--------|-----------|--------|
| 🥇 Gold | > ₹50,000 | High-value loyal customers |
| 🥈 Silver | ₹20,000 – ₹50,000 | Growing repeat customers |
| 🥉 Bronze | < ₹20,000 | Low spending or new users |

---
## Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Flask (Python) |
| ML Model | Scikit-Learn |
| UI | HTML, Bootstrap |
| Charts | Chart.js |
| PDF | FPDF |
| Deployment | Local / Cloud Ready |

---

