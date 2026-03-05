import psycopg2
from psycopg2.extras import RealDictCursor

class DatabaseConnection:
    def __init__(self):
        self.connection = psycopg2.connect(
            host = "localhost",
            database = "store",
            user = "postgres",
            password = "2@Postdb"
        )

    def get_cursor(self):  # it like a communication channel between Python and database
        return self.connection.cursor(cursor_factory=RealDictCursor)
    
    def commit(self):
        self.connection.commit() # Save changes permanently,Without commit → changes disappear.

    def close(self):
        self.connection.close()