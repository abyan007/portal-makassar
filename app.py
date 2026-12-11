import re
from flask import Flask, render_template, request
from services_data import CATEGORIES, SERVICES, POPULAR_SERVICES

app = Flask(__name__)


def matches_query(service, query):
    if not query:
        return True
    pattern = re.compile(r"(?:^|[\s,/+()-])" + re.escape(query), re.IGNORECASE)
    terms = [service["name"]] + [
        kw.strip() for kw in service.get("keywords", "").split(",") if kw.strip()
    ]
    return any(pattern.search(term) for term in terms)


@app.route("/")
def index():
    selected_category = request.args.get("category", "").strip()
    search_query = request.args.get("q", "").strip()

    filtered_services = SERVICES
    if selected_category and selected_category in CATEGORIES:
        filtered_services = [
            service for service in filtered_services
            if service["category"] == selected_category
        ]
    else:
        selected_category = ""

    if search_query:
        filtered_services = [
            service for service in filtered_services
            if matches_query(service, search_query)
        ]

    return render_template(
        "index.html",
        categories=CATEGORIES,
        services=filtered_services,
        popular_services=POPULAR_SERVICES,
        selected_category=selected_category,
        search_query=search_query,
        total_all=len(SERVICES),
    )


if __name__ == "__main__":
    app.run(debug=True)