from database.db_connection import DatabaseConnection
from datetime import datetime

class GatePassModel:
    def __init__(self):
        self.db = DatabaseConnection()

    def issue_gatepass(self, visitor_id, expiry_time, issued_by_user_id=1):
        """
        Issues a new gate pass.
        :param visitor_id: ID of the visitor
        :param expiry_time: Datetime object for expiration
        :param issued_by_user_id: ID of the user issuing the pass (default 1 for now)
        :return: True if successful, False otherwise
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            query = """
                INSERT INTO GatePass (VisitorID, IssuedBy, IssueTime, ExpiryTime, Status)
                VALUES (?, ?, GETDATE(), ?, 'Active')
            """
            cursor.execute(query, (visitor_id, issued_by_user_id, expiry_time))
            conn.commit()
            return True
        except Exception as e:
            print(f"Error issuing gate pass: {e}")
            return False

    def get_active_passes(self):
        """
        Get all active passes.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            query = """
                SELECT g.GatePassID, v.FullName, g.IssueTime, g.ExpiryTime 
                FROM GatePass g
                JOIN Visitors v ON g.VisitorID = v.VisitorID
                WHERE g.Status = 'Active'
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching active passes: {e}")
            return []
