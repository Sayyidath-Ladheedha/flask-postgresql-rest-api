from flask import Blueprint, request, jsonify
from repositories.category_repository import CategoryRepository

category_bp = Blueprint("categories", __name__)
repo = CategoryRepository()


@category_bp.route("/categories", methods=["GET"])
def get_categories():
    return jsonify(repo.get_all())


@category_bp.route("/categories/<int:category_id>", methods=["GET"])
def get_category(category_id):
    category = repo.get_by_id(category_id)
    if not category:
        return jsonify({"error": "Category not found"}), 404
    return jsonify(category)


@category_bp.route("/categories", methods=["POST"])
def create_category():
    data = request.json
    category = repo.create(data["category_name"])
    return jsonify(category), 201


@category_bp.route("/categories/<int:category_id>", methods=["PUT"])
def update_category(category_id):
    data = request.json
    category = repo.update(category_id, data["category_name"])
    if not category:
        return jsonify({"error": "Category not found"}), 404
    return jsonify(category)


@category_bp.route("/categories/<int:category_id>", methods=["DELETE"])
def delete_brand(category_id):

    brand = repo.get_by_id(category_id)
    if not brand:
        return jsonify({"error": "category not found"}), 404

    products = repo.get_products_by_brand(category_id)
    if products:
        return jsonify({
            "error": "Cannot delete category because products are using it"
        }), 400

    repo.delete(category_id)

    return jsonify({"message": "category deleted successfully"}), 200