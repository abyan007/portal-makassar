from flask import Flask, render_template
from services_data import get_all_services, get_categories, get_popular_services

app = Flask(__name__)


@app.route("/")
def beranda():
    return render_template(
        "index.html",
        initial_page="beranda",
        services=get_all_services(),
        categories=get_categories(),
        popular_services=get_popular_services(),
    )


@app.route("/layanan")
def layanan():
    return render_template(
        "index.html",
        initial_page="layanan",
        services=get_all_services(),
        categories=get_categories(),
        popular_services=get_popular_services(),
    )


if __name__ == "__main__":
    app.run(debug=True)