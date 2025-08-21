from flask import Flask
import os
from dotenv import load_dotenv
from currency.routes import currency_bp

load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config["API_KEY"] = os.getenv("EXCHANGE_API_KEY")
    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "default_secret")
    app.register_blueprint(currency_bp)
    
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
