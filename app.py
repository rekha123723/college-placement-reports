import os
from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

EXCEL_PATH = os.environ.get(
    "EXCEL_PATH",
    r"C:\Users\nandu\Downloads\college placement report.xlsx"
)


def load_data():
    return pd.read_excel(EXCEL_PATH)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/search", methods=["POST"])
def search():
    college_name = request.form.get("CollegeName", "").strip().lower()
    college_code = request.form.get("CollegeCode", "").strip().lower()
    year_raw = request.form.get("Year", "").strip()

    try:
        year = int(year_raw)
    except ValueError:
        return render_template("index.html", found=False)

    try:
        df = load_data()
    except Exception:
        return render_template("index.html", found=False)

    matches = df[
        (df["College Name"].astype(str).str.strip().str.lower() == college_name) &
        (df["College Code"].astype(str).str.strip().str.lower() == college_code) &
        (df["Year"] == year)
    ]

    if matches.empty:
        return render_template("index.html", found=False)

    tables = matches.to_html(classes="placement-table", index=False)
    return render_template("index.html", found=True, tables=tables)


if __name__ == "__main__":
    app.run(debug=True, port=5000)