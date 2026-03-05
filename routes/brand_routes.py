from flask import Blueprint, request, jsonify
from repositories.brand_repository import BrandRepository

brand_bp = Blueprint("brands", __name__)
repo = BrandRepository()


@brand_bp.route("/brands", methods=["GET"])
def get_brands():
    return jsonify(repo.get_all())


@brand_bp.route("/brands/<int:brand_id>", methods=["GET"])
def get_brand(brand_id):
    brand = repo.get_by_id(brand_id)
    if not brand:
        return jsonify({"error": "Brand not found"}), 404
    return jsonify(brand)


@brand_bp.route("/brands", methods=["POST"])
def create_brand():
    data = request.json
    brand = repo.create(data["brand_name"])
    return jsonify(brand), 201


@brand_bp.route("/brands/<int:brand_id>", methods=["PUT"])
def update_brand(brand_id):
    data = request.json
    brand = repo.update(brand_id, data["brand_name"])
    if not brand:
        return jsonify({"error": "Brand not found"}), 404
    return jsonify(brand)


@brand_bp.route("/brands/<int:brand_id>", methods=["DELETE"])
def delete_brand(brand_id):

    brand = repo.get_by_id(brand_id)
    if not brand:
        return jsonify({"error": "Brand not found"}), 404

    products = repo.get_products_by_brand(brand_id)
    if products:
        return jsonify({
            "error": "Cannot delete brand because products are using it"
        }), 400

    repo.delete(brand_id)

    return jsonify({"message": "Brand deleted successfully"}), 200