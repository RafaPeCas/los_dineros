import requests
from flask import current_app

def get_rates():
    url = f"https://v6.exchangerate-api.com/v6/{current_app.config['API_KEY']}/latest/USD"
    response = requests.get(url)
    if response.status_code != 200:
        return None
    data = response.json()
    return data.get("conversion_rates", {})

def transform_currency(amount, from_currency, to_currency, rates):
    if from_currency != "USD":
        amount = amount / rates.get(from_currency, 1)
    return amount * rates.get(to_currency, 1)

def calculate_interest(tir, amount):
    tir = tir/100
    annual_intrest = amount * tir
    diary_intrest = annual_intrest/365
    capitalizacion_diaria = amount * (1 + tir/365)**365 - amount
    
    return annual_intrest, diary_intrest, capitalizacion_diaria

def future_value_with_monthly_contributions(P, r, PMT, t_years):
    n = 12  # mensual
    r = r / 100  # convertir a decimal
    FV = P * (1 + r/n)**(n*t_years) + PMT * (((1 + r/n)**(n*t_years) - 1) / (r/n))
    return FV