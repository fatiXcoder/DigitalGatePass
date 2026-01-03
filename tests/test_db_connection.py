import unittest
from unittest.mock import patch, MagicMock
from database.db_connection import DatabaseConnection

class TestDatabaseConnection(unittest.TestCase):
    def setUp(self):
        # Reset the singleton before each test
        DatabaseConnection._instance = None
        DatabaseConnection._connection = None

    @patch('pyodbc.connect')
    def test_singleton_behavior(self, mock_connect):
        # Arrange
        mock_connect.return_value = MagicMock()
        
        # Act
        db1 = DatabaseConnection()
        db2 = DatabaseConnection()
        
        # Assert
        self.assertIs(db1, db2, "DatabaseConnection should be a Singleton")

    @patch('pyodbc.connect')
    def test_get_connection_creates_new_if_none(self, mock_connect):
        # Arrange
        mock_conn_obj = MagicMock()
        mock_connect.return_value = mock_conn_obj
        
        db = DatabaseConnection()
        
        # Act
        conn1 = db.get_connection()
        conn2 = db.get_connection()
        
        # Assert
        # Should call connect only once
        mock_connect.assert_called_once()
        self.assertIs(conn1, conn2)
        self.assertEqual(conn1, mock_conn_obj)

if __name__ == '__main__':
    unittest.main()
