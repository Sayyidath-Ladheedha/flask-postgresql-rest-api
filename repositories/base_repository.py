from db.connection import DatabaseConnection

class BaseRepository:
    def __init__(self):
        self.db = DatabaseConnection()

    def execute_query(self, query, params=None, fetch_one=False, fetch_all=False):
        cursor = self.db.get_cursor()
        cursor.execute(query, params)

        result = None
        if fetch_one:
            result = cursor.fetchone()
        elif fetch_all:
            result = cursor.fetchall()

        self.db.commit()
        cursor.close()
        return result