import mysql.connector

class DBConnection:
    def __init__(self):
        self.host = "localhost"
        self.username = "root"
        self.password = "root_secret_password"
        self.database = "hr"

    def connect(self):
        try:
            self.cnx = mysql.connector.connect(
                host=self.host,
                user=self.username,
                password=self.password,
                database=self.database
            )
            return True
        except mysql.connector.Error as err:
            print(f"Error connecting to MySQL: {err}")
            return False

    def execute_query(self, query):
        try:
            cursor = self.cnx.cursor()
            cursor.execute(query)
            results = cursor.fetchall()
            return results
        except mysql.connector.Error as err:
            print(f"Error executing query: {err}")
            return None       


# Usage example
db_connection = DBConnection()

if db_connection.connect():
    print("Connected to MySQL database successfully!")
else:
    print("Failed to connect to MySQL database.")

query = "SELECT * FROM employees"

result = db_connection.execute_query(query)

if result:
    for row in result: print(row)
else:
    print("No results found.")
