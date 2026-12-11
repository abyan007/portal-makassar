# app.py
from flask import Flask, render_template, request
from services_data import CATEGORIES, SERVICES

app = Flask(__name__)


@app.route("/")
def index():
    selected_category = request.args.get("category", "").strip()

    if selected_category and selected_category in CATEGORIES:
        filtered_services = [
            service for service in SERVICES if service["category"] == selected_category
        ]
    else:
        selected_category = ""
        filtered_services = SERVICES

    return render_template(
        "index.html",
        categories=CATEGORIES,
        services=filtered_services,
        selected_category=selected_category,
        total_all=len(SERVICES),
    )


if __name__ == "__main__":
    app.run(debug=True)