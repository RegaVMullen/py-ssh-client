"""Test suite for SSH client."""

import unittest
from unittest.mock import Mock, patch, MagicMock
from ssh_client.client import SSHClient


class TestSSHClient(unittest.TestCase):
    """Tests for SSHClient class."""

    def test_init_with_key(self):
        """Test initialization with SSH key."""
        client = SSHClient(
            host="example.com",
            username="user",
            key_path="/home/user/.ssh/id_rsa"
        )
        self.assertEqual(client.host, "example.com")
        self.assertEqual(client.username, "user")
        self.assertEqual(client.key_path, "/home/user/.ssh/id_rsa")

    def test_init_with_password(self):
        """Test initialization with password."""
        client = SSHClient(
            host="example.com",
            username="user",
            password="password123"
        )
        self.assertEqual(client.password, "password123")

    def test_init_without_auth(self):
        """Test that initialization fails without authentication method."""
        with self.assertRaises(ValueError):
            SSHClient(
                host="example.com",
                username="user"
            )

    @patch('paramiko.SSHClient')
    def test_connect_with_key(self, mock_paramiko):
        """Test SSH connection with key."""
        client = SSHClient(
            host="example.com",
            username="user",
            key_path="/home/user/.ssh/id_rsa"
        )
        client.connect()

        # Verify connect was called with correct parameters
        mock_instance = mock_paramiko.return_value
        mock_instance.connect.assert_called_once()
        call_args = mock_instance.connect.call_args
        self.assertEqual(call_args.kwargs['hostname'], "example.com")
        self.assertEqual(call_args.kwargs['username'], "user")

    def test_execute_without_connection(self):
        """Test that execute fails without connection."""
        client = SSHClient(
            host="example.com",
            username="user",
            password="pass"
        )
        with self.assertRaises(RuntimeError):
            client.execute("ls -la")


class TestSFTPClient(unittest.TestCase):
    """Tests for SFTPClient class."""

    def test_init_without_connection(self):
        """Test SFTP initialization without SSH connection."""
        from ssh_client.sftp import SFTPClient
        
        mock_ssh = Mock()
        mock_ssh.client = None

        with self.assertRaises(RuntimeError):
            SFTPClient(mock_ssh)


if __name__ == "__main__":
    unittest.main()
