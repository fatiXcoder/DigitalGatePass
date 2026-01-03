from database.db_connection import DatabaseConnection

class SecurityModel:
    def __init__(self):
        self.db = DatabaseConnection()

    def check_in(self, gatepass_id):
        """
        Records the entry of a visitor.
        Returns (Success, Message).
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            # 1. Validate GatePass exists and is Active
            cursor.execute("SELECT Status, ExpiryTime FROM GatePass WHERE GatePassID = ?", (gatepass_id,))
            gp = cursor.fetchone()
            
            if not gp:
                return False, "Gate Pass ID not found."
            
            status, expiry = gp
            # Note: In a real app we'd compare ExpiryTime vs Now, assume valid for now
            if status != 'Active':
                return False, f"Gate Pass is {status}."

            # 2. Check if already checked in (without exit)
            cursor.execute("""
                SELECT LogID FROM SecurityLog 
                WHERE GatePassID = ? AND ExitTime IS NULL
            """, (gatepass_id,))
            if cursor.fetchone():
                return False, "Visitor is already checked in (no exit recorded)."

            # 3. Insert Log
            query = "INSERT INTO SecurityLog (GatePassID, EntryTime) VALUES (?, GETDATE())"
            cursor.execute(query, (gatepass_id,))
            conn.commit()
            return True, "Check-In Successful."

        except Exception as e:
            print(f"Error checking in: {e}")
            return False, str(e)

    def check_out(self, gatepass_id):
        """
        Records the exit of a visitor.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            
            # 1. Find open entry record
            cursor.execute("""
                SELECT TOP 1 LogID FROM SecurityLog 
                WHERE GatePassID = ? AND ExitTime IS NULL 
                ORDER BY EntryTime DESC
            """, (gatepass_id,))
            row = cursor.fetchone()
            
            if not row:
                return False, "No active Check-In found for this ID."
            
            log_id = row[0]

            # 2. Update ExitTime
            cursor.execute("UPDATE SecurityLog SET ExitTime = GETDATE() WHERE LogID = ?", (log_id,))
            conn.commit()
            return True, "Check-Out Successful."

        except Exception as e:
            print(f"Error checking out: {e}")
            return False, str(e)

    def get_recent_logs(self):
        """
        Fetch recent 20 logs for display.
        """
        try:
            conn = self.db.get_connection()
            cursor = conn.cursor()
            query = """
                SELECT TOP 20 sl.LogID, gp.GatePassID, v.FullName, sl.EntryTime, sl.ExitTime 
                FROM SecurityLog sl
                JOIN GatePass gp ON sl.GatePassID = gp.GatePassID
                JOIN Visitors v ON gp.VisitorID = v.VisitorID
                ORDER BY sl.EntryTime DESC
            """
            cursor.execute(query)
            return cursor.fetchall()
        except Exception as e:
            print(f"Error fetching logs: {e}")
            return []
