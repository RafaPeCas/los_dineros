from flask import Blueprint, render_template, request
from .services import get_rates, transform_currency

currency_bp = Blueprint("currency", __name__)

@currency_bp.route("/", methods=["GET", "POST"])
def index():
    result = None
    if request.method == "POST":
        rates = get_rates()
        if rates:
            try:
                amount = float(request.form["amount"])
                from_currency = request.form["from_currency"].upper()
                to_currency = request.form["to_currency"].upper()
                result = transform_currency(amount, from_currency, to_currency, rates)
            except (ValueError, KeyError):
                result = "Error: Moneda no válida o cantidad incorrecta"
    return render_template("index.html", result=result)

@currency_bp.route("/about")
def about():
    return render_template("about.html")
