from flask import Blueprint, request, jsonify
from repositories.product_repository import ProductRepository

product_bp = Blueprint("products", __name__)
repo = ProductRepository()

@product_bp.route("/products", methods=["GET"])
def get_products():
    return jsonify(repo.get_all())

@product_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = repo.get_by_id(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

@product_bp.route("/products", methods=["POST"])
def create_product():
    data = request.json
    product = repo.create(
        data["product_name"],
        data["price"],
        data["category_id"],
        data["brand_id"]
    )
    return jsonify(product), 201

@product_bp.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    data = request.json
    product = repo.update(
        product_id,
        data["product_name"],
        data["price"],
        data["category_id"],
        data["brand_id"]
    )
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify(product)

@product_bp.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = repo.delete(product_id)
    if not product:
        return jsonify({"error": "Product not found"}), 404
    return jsonify({"message": "Deleted successfully"})