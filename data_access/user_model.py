from database.db_connection import DatabaseConnection

class UserModel:
    def __init__(self):
        self.db = DatabaseConnection()

    def authenticate_user(self, username, password):
        """
        Authenticates a user against the database.
        Returns the role if successful, None otherwise.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            # Use parametrized queries to prevent SQL Injection
            query = "SELECT Role, Password FROM Users WHERE Username = ?"
            cursor.execute(query, (username,))
            result = cursor.fetchone()
            
            if result:
                role, stored_password = result
                # In a real app, use hashing (e.g., bcrypt).
                # Here we compare plain text as per the initial script comment/assumption.
                if password == stored_password:
                    return role
            
            return None
        except Exception as e:
            print(f"Error authenticating user: {e}")
            return None
