from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

DATA_FILE = "responses.csv"

# Ensure CSV exists with headers
if not os.path.exists(DATA_FILE):
    with open(DATA_FILE, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["timestamp", "plot_type", "social", "environmental", "physical"])

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    plot_type = request.form.get("plot_type")  # "present" or "future"
    social = request.form.get("social")
    environmental = request.form.get("environmental")
    physical = request.form.get("physical")

    with open(DATA_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([request.date, plot_type, social, environmental, physical])

    return redirect("/")
    
if __name__ == "__main__":
    app.run(debug=True)
