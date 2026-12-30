from pathlib import Path
import os

from flask import Flask, flash, redirect, render_template, request, send_file, url_for

from email_analyzer.detector import analyze_email
from email_analyzer.email_reader import read_uploaded_email
from email_analyzer.report_generator import create_csv_report

BASE_DIR = Path(__file__).resolve().parent
REPORT_FOLDER = BASE_DIR / "reports"
REPORT_FOLDER.mkdir(exist_ok=True)

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY", "local-development-key-change-before-deployment"
)
app.config["MAX_CONTENT_LENGTH"] = 10 * 1024 * 1024  # 10 MB total request limit

# Simple in-memory storage for this learning project. Results reset when the app restarts.
analysis_results = []


@app.route("/", methods=["GET", "POST"])
def index():
    global analysis_results

    if request.method == "POST":
        uploaded_files = request.files.getlist("email_files")
        if not uploaded_files or all(not item.filename for item in uploaded_files):
            flash("Please choose at least one .eml or .txt file.")
            return redirect(url_for("index"))

        new_results = []
        for uploaded_file in uploaded_files:
            if not uploaded_file.filename:
                continue

            suffix = Path(uploaded_file.filename).suffix.lower()
            if suffix not in {".eml", ".txt"}:
                flash(
                    f"Skipped {Path(uploaded_file.filename).name}: "
                    "only .eml and .txt files are supported."
                )
                continue

            try:
                email_data = read_uploaded_email(uploaded_file, suffix)
                new_results.append(analyze_email(email_data))
            except Exception as error:
                flash(f"Could not read {Path(uploaded_file.filename).name}: {error}")

        analysis_results = new_results
        if new_results:
            flash(f"Analysis completed for {len(new_results)} email(s).")
        return redirect(url_for("index"))

    counts = {
        "total": len(analysis_results),
        "legitimate": sum(item["status"] == "Legitimate" for item in analysis_results),
        "suspicious": sum(item["status"] == "Suspicious" for item in analysis_results),
        "inconclusive": sum(item["status"] == "Inconclusive" for item in analysis_results),
    }
    return render_template("index.html", results=analysis_results, counts=counts)


@app.route("/download-report")
def download_report():
    if not analysis_results:
        flash("Analyze at least one email before downloading a report.")
        return redirect(url_for("index"))

    report_path = REPORT_FOLDER / "email_analysis_report.csv"
    create_csv_report(analysis_results, report_path)
    return send_file(
        report_path,
        as_attachment=True,
        download_name="email_analysis_report.csv",
        mimetype="text/csv",
    )


@app.route("/clear")
def clear_results():
    global analysis_results
    analysis_results = []
    flash("The current results have been cleared.")
    return redirect(url_for("index"))


if __name__ == "__main__":
    # Debug mode is disabled by default. Keep this learning server local.
    app.run(host="127.0.0.1", port=5000, debug=False)
