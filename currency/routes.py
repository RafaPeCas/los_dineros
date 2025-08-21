from flask import Blueprint, render_template, request
from .services import get_rates, transform_currency, calculate_interest, future_value_with_monthly_contributions

currency_bp = Blueprint("currency", __name__)

@currency_bp.route("/", methods=["GET", "POST"])
def index():
    result = None
    annual = diario = compuesto = None
    fv_result = None

    if "convert_currency" in request.form:
        rates = get_rates()
        if rates:
            try:
                amount = float(request.form["amount"])
                from_currency = request.form["from_currency"].upper()
                to_currency = request.form["to_currency"].upper()
                result = transform_currency(amount, from_currency, to_currency, rates)
            except (ValueError, KeyError):
                result = "Error: Moneda no válida o cantidad incorrecta"

    if "calc_interest" in request.form:
        try:
            amount = float(request.form["interest_amount"])
            tir = float(request.form["interest_tir"])
            from_currency = request.form["interest_from_currency"]
            to_currency = request.form["interest_to_currency"]

            annual, diario, compuesto = calculate_interest(tir, amount)

            rates = get_rates()
            if rates:
                compuesto_converted = transform_currency(compuesto, from_currency, to_currency, rates)
            else:
                compuesto_converted = None

        except (ValueError, KeyError):
            annual = diario = compuesto = compuesto_converted = None

    if "calc_fv" in request.form:
        P = float(request.form["fv_principal"])
        tir = float(request.form["fv_tir"])
        PMT = float(request.form["fv_monthly"])
        t_years = float(request.form["fv_years"])
        fv_result = future_value_with_monthly_contributions(P, tir, PMT, t_years)

    return render_template(
        "index.html",
        result=result,
        annual=annual,
        diario=diario,
        compuesto=compuesto,
        fv_result=fv_result,
        compuesto_converted=compuesto_converted
    )

@currency_bp.route("/about")
def about():
    return render_template("about.html")
