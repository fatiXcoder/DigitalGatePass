import unittest
from unittest.mock import MagicMock, patch
from data_access.visitor_model import VisitorModel

class TestVisitorModel(unittest.TestCase):
    def setUp(self):
        # Patch the DatabaseConnection to return a mock
        self.patcher = patch('data_access.visitor_model.DatabaseConnection')
        self.mock_db_cls = self.patcher.start()
        self.mock_db_instance = self.mock_db_cls.return_value
        self.mock_conn = MagicMock()
        self.mock_cursor = MagicMock()
        
        self.mock_db_instance.get_connection.return_value = self.mock_conn
        self.mock_conn.cursor.return_value = self.mock_cursor
        
        self.visitor_model = VisitorModel()

    def tearDown(self):
        self.patcher.stop()

    def test_add_visitor_success(self):
        # Arrange
        self.mock_cursor.execute.return_value = None
        
        # Act
        result = self.visitor_model.add_visitor("John Doe", "1234567890", "42101-1234567-1", "Meeting")
        
        # Assert
        self.assertTrue(result)
        self.mock_conn.commit.assert_called_once()
        # Verify correct SQL and params
        args, _ = self.mock_cursor.execute.call_args
        self.assertIn("INSERT INTO Visitors", args[0])
        self.assertEqual(args[1], ("John Doe", "1234567890", "42101-1234567-1", "Meeting"))

    def test_add_visitor_failure(self):
        # Arrange
        self.mock_cursor.execute.side_effect = Exception("DB Error")
        
        # Act
        result = self.visitor_model.add_visitor("John Doe", "123", "123", "Purpose")
        
        # Assert
        self.assertFalse(result)

if __name__ == '__main__':
    unittest.main()
