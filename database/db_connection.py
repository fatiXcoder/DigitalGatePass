import pyodbc

class DatabaseConnection:
    _instance = None
    _connection = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance

    def get_connection(self):
        """
        Returns a database connection.
        """
        if self._connection is None:
            try:
                server = r'DESKTOP-R9BSCJM\SQLEXPRESS'
                database = 'DigitalGatePassDB'

                connection_string = (
                    f'DRIVER={{ODBC Driver 17 for SQL Server}};'
                    f'SERVER={server};'
                    f'DATABASE={database};'
                    f'Trusted_Connection=yes;'
                )

                self._connection = pyodbc.connect(connection_string)
                print("Database connection established successfully.")
            except pyodbc.Error as e:
                print(f"Error connecting to database: {e}")
                raise e

        return self._connection

    def close_connection(self):
        if self._connection:
            self._connection.close()
            self._connection = None
            print("Database connection closed.")


if __name__ == "__main__":
    db = DatabaseConnection()
    conn = db.get_connection()