import unittest
from unittest.mock import MagicMock, patch
from data_access.security_model import SecurityModel

class TestSecurityModel(unittest.TestCase):
    def setUp(self):
        self.patcher = patch('data_access.security_model.DatabaseConnection')
        self.mock_db_cls = self.patcher.start()
        self.mock_db_instance = self.mock_db_cls.return_value
        self.mock_conn = MagicMock()
        self.mock_cursor = MagicMock()
        
        self.mock_db_instance.get_connection.return_value = self.mock_conn
        self.mock_conn.cursor.return_value = self.mock_cursor
        
        self.model = SecurityModel()

    def tearDown(self):
        self.patcher.stop()

    def test_check_in_success(self):
        # Arrange
        self.mock_cursor.fetchone.side_effect = [
            ('Active', '2025-12-31'), # GatePass Valid
            None # Not already checked in
        ]
        
        # Act
        success, msg = self.model.check_in(1)
        
        # Assert
        self.assertTrue(success)
        self.assertIn("Successful", msg)
        self.mock_cursor.execute.assert_called()

    def test_check_in_fail_invalid_pass(self):
        # Arrange
        self.mock_cursor.fetchone.return_value = None # No pass found
        
        # Act
        success, msg = self.model.check_in(99)
        
        # Assert
        self.assertFalse(success)
        self.assertIn("not found", msg)

if __name__ == '__main__':
    unittest.main()
