from database.db_connection import DatabaseConnection

class VisitorModel:
    def __init__(self):
        self.db = DatabaseConnection()

    def add_visitor(self, full_name, contact, cnic, purpose):
        """
        Adds a new visitor to the database.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            query = """
                INSERT INTO Visitors (FullName, ContactNumber, CNIC, Purpose)
                VALUES (?, ?, ?, ?)
            """
            cursor.execute(query, (full_name, contact, cnic, purpose))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error adding visitor: {e}")
            return False

    def get_all_visitors(self):
        """
        Retrieves all visitors from the database.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            query = "SELECT VisitorID, FullName, ContactNumber, CNIC, Purpose FROM Visitors"
            cursor.execute(query)
            rows = cursor.fetchall()
            
            # Convert to list of tuples/dicts if needed, or return rows directly
            return rows
        except Exception as e:
            print(f"Error fetching visitors: {e}")
            return []

    def delete_visitor(self, visitor_id):
        """
        Deletes a visitor by ID.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            query = "DELETE FROM Visitors WHERE VisitorID = ?"
            cursor.execute(query, (visitor_id,))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error deleting visitor: {e}")
            return False
