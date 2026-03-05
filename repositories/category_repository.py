from repositories.base_repository import BaseRepository

class CategoryRepository(BaseRepository):

    def get_all(self):
        query = "SELECT * FROM categories;"
        return self.execute_query(query, fetch_all=True)

    def get_by_id(self, category_id):
        query = "SELECT * FROM categories WHERE category_id = %s;"
        return self.execute_query(query, (category_id,), fetch_one=True)

    def create(self, category_name):
        query = """
            INSERT INTO categories (category_name)
            VALUES (%s)
            RETURNING *;
        """
        return self.execute_query(query, (category_name,), fetch_one=True)

    def update(self, category_id, category_name):
        query = """
            UPDATE categories
            SET category_name=%s
            WHERE category_id=%s
            RETURNING *;
        """
        return self.execute_query(query, (category_name, category_id), fetch_one=True)

    def delete(self, category_id):
        query = "DELETE FROM categories WHERE category_id=%s RETURNING *;"
        return self.execute_query(query, (category_id,), fetch_one=True)
    
    def get_products_by_brand(self, category_id):
        query = "SELECT * FROM products WHERE category_id = %s;"
        return self.execute_query(query, (category_id,), fetch_all=True)