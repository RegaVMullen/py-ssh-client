"""Test suite for config management."""

import unittest
from unittest.mock import patch, mock_open
from ssh_client.config import load_config, save_config
import json


class TestConfig(unittest.TestCase):
    """Tests for configuration management."""

    @patch('ssh_client.config.get_config_path')
    def test_load_config_not_found(self, mock_path):
        """Test loading config when file doesn't exist."""
        from pathlib import Path
        mock_path.return_value = Path("/nonexistent/path")
        
        config = load_config()
        self.assertEqual(config, {"hosts": {}})

    @patch('ssh_client.config.get_config_path')
    @patch('builtins.open', new_callable=mock_open, read_data='{"hosts": {"test": {"host": "example.com"}}}')
    def test_load_config_success(self, mock_file, mock_path):
        """Test successful config loading."""
        from pathlib import Path
        mock_path.return_value = Path("/home/user/.ssh_client/config.json")
        
        config = load_config()
        self.assertIn("hosts", config)
        self.assertIn("test", config["hosts"])

    @patch('ssh_client.config.get_config_path')
    @patch('builtins.open', new_callable=mock_open)
    def test_save_config(self, mock_file, mock_path):
        """Test config saving."""
        from pathlib import Path
        mock_path.return_value = Path("/home/user/.ssh_client/config.json")
        
        config = {"hosts": {"test": {"host": "example.com", "username": "user"}}}
        save_config(config)
        
        mock_file.assert_called_once()


if __name__ == "__main__":
    unittest.main()
