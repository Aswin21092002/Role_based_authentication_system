from flask import Flask
from config import Config
from models import mysql
from routes.auth_routes import auth_bp
from routes.profile_routes import profile_bp
from flask_swagger_ui import get_swaggerui_blueprint

app = Flask(__name__)
app.config.from_object(Config)

mysql.init_app(app)

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(profile_bp)

# Swagger UI setup
SWAGGER_URL = '/swagger'
API_URL = '/static/swagger.json'  # make sure this file exists

swaggerui_blueprint = get_swaggerui_blueprint(
    SWAGGER_URL,
    API_URL,
    config={  # Swagger UI config overrides
        'app_name': "Role Based Auth API"
    }
)
app.register_blueprint(swaggerui_blueprint, url_prefix=SWAGGER_URL)

if __name__ == '__main__':
    app.run(debug=True)

