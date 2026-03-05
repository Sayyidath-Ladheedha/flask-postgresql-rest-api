from flask import Flask
from routes.product_routes import product_bp
from routes.category_routes import category_bp
from routes.brand_routes import brand_bp

def create_app():
    app = Flask(__name__)
    app.register_blueprint(product_bp)
    app.register_blueprint(category_bp)
    app.register_blueprint(brand_bp)
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)