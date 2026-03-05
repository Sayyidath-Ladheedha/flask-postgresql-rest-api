from repositories.base_repository import BaseRepository

class BrandRepository(BaseRepository):

    def get_all(self):
        query = "SELECT * FROM brands;"
        return self.execute_query(query, fetch_all=True)

    def get_by_id(self, brand_id):
        query = "SELECT * FROM brands WHERE brand_id = %s;"
        return self.execute_query(query, (brand_id,), fetch_one=True)

    def create(self, brand_name):
        query = """
            INSERT INTO brands (brand_name)
            VALUES (%s)
            RETURNING *;
        """
        return self.execute_query(query, (brand_name,), fetch_one=True)

    def update(self, brand_id, brand_name):
        query = """
            UPDATE brands
            SET brand_name=%s
            WHERE brand_id=%s
            RETURNING *;
        """
        return self.execute_query(query, (brand_name, brand_id), fetch_one=True)

    def delete(self, brand_id):
        query = "DELETE FROM brands WHERE brand_id=%s RETURNING *;"
        return self.execute_query(query, (brand_id,), fetch_one=True)

    def get_products_by_brand(self, brand_id):
        query = "SELECT * FROM products WHERE brand_id = %s;"
        return self.execute_query(query, (brand_id,), fetch_all=True)