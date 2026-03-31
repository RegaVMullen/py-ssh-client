"""Test suite for SFTP client."""

import unittest
from unittest.mock import Mock, patch, MagicMock
from ssh_client.sftp import SFTPClient
from pathlib import Path
import tempfile


class TestSFTPClient(unittest.TestCase):
    """Tests for SFTPClient class."""

    def setUp(self):
        """Set up test fixtures."""
        self.mock_ssh = Mock()
        self.mock_sftp = Mock()
        self.mock_ssh.client = Mock()
        self.mock_ssh.client.open_sftp.return_value = self.mock_sftp

    def test_upload_file_not_found(self):
        """Test upload fails when local file doesn't exist."""
        sftp = SFTPClient(self.mock_ssh)
        
        with self.assertRaises(FileNotFoundError):
            sftp.upload("/nonexistent/file", "/remote/path")

    def test_upload_success(self):
        """Test successful file upload."""
        sftp = SFTPClient(self.mock_ssh)
        
        # Create a temporary file
        with tempfile.NamedTemporaryFile(delete=False) as tmp:
            tmp.write(b"test content")
            tmp_path = tmp.name
        
        try:
            sftp.upload(tmp_path, "/remote/path")
            self.mock_sftp.put.assert_called_once()
        finally:
            Path(tmp_path).unlink()

    def test_download_remote_not_found(self):
        """Test download fails when remote file doesn't exist."""
        sftp = SFTPClient(self.mock_ssh)
        self.mock_sftp.stat.side_effect = IOError("File not found")
        
        with self.assertRaises(FileNotFoundError):
            sftp.download("/remote/file", "/local/path")

    def test_exists_file_exists(self):
        """Test exists returns True for existing file."""
        sftp = SFTPClient(self.mock_ssh)
        self.mock_sftp.stat.return_value = Mock()
        
        result = sftp.exists("/remote/file")
        self.assertTrue(result)

    def test_exists_file_not_found(self):
        """Test exists returns False for missing file."""
        sftp = SFTPClient(self.mock_ssh)
        self.mock_sftp.stat.side_effect = IOError("File not found")
        
        result = sftp.exists("/remote/file")
        self.assertFalse(result)


if __name__ == "__main__":
    unittest.main()
