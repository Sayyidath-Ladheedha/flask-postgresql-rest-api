from repositories.base_repository import BaseRepository

class ProductRepository(BaseRepository):

    def get_all(self):
        query = "SELECT * FROM products;"
        return self.execute_query(query, fetch_all=True)

    def get_by_id(self, product_id):
        query = "SELECT * FROM products WHERE product_id = %s;"
        return self.execute_query(query, (product_id,), fetch_one=True)

    def create(self, product_name, price, category_id, brand_id):
        query = """
            INSERT INTO products (product_name, price, category_id, brand_id)
            VALUES (%s, %s, %s, %s)
            RETURNING *;
        """
        return self.execute_query(
            query,
            (product_name, price, category_id, brand_id),
            fetch_one=True
        )

    def update(self, product_id, product_name, price, category_id, brand_id):
        query = """
            UPDATE products
            SET product_name=%s, price=%s, category_id=%s, brand_id=%s
            WHERE product_id=%s
            RETURNING *;
        """
        return self.execute_query(
            query,
            (product_name, price, category_id, brand_id, product_id),
            fetch_one=True
        )

    def delete(self, product_id):
        query = "DELETE FROM products WHERE product_id=%s RETURNING *;"
        return self.execute_query(query, (product_id,), fetch_one=True)