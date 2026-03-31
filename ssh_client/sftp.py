"""
SFTP (SSH File Transfer Protocol) client for file operations.
Wraps paramiko's SFTP functionality with a simplified interface.
"""

import os
import paramiko
from typing import Optional
from pathlib import Path


class SFTPClient:
    """
    SFTP file transfer client using SSH connection.
    Handles uploading and downloading files.
    """

    def __init__(self, ssh_client):
        """
        Initialize SFTP client with an existing SSH connection.

        Args:
            ssh_client: Connected SSHClient instance
        """
        if not ssh_client.client:
            raise RuntimeError(
                "SSH client not connected. Call ssh_client.connect() first."
            )
        self.ssh_client = ssh_client
        self.sftp = ssh_client.client.open_sftp()

    def upload(
        self,
        local_path: str,
        remote_path: str,
        callback=None,
    ) -> None:
        """
        Upload a file to remote server using SFTP.

        Args:
            local_path: Path to local file
            remote_path: Destination path on remote server
            callback: Optional progress callback function

        Raises:
            FileNotFoundError: If local file doesn't exist
            IOError: If file transfer fails
        """
        local_path = Path(local_path)

        if not local_path.exists():
            raise FileNotFoundError(f"Local file not found: {local_path}")

        try:
            # Create remote directory if it doesn't exist
            remote_dir = os.path.dirname(remote_path)
            if remote_dir:
                try:
                    self.sftp.stat(remote_dir)
                except IOError:
                    self._create_remote_dir(remote_dir)

            # Upload file
            self.sftp.put(str(local_path), remote_path, callback=callback)

        except IOError as e:
            raise IOError(f"Failed to upload {local_path} to {remote_path}: {str(e)}")

    def download(
        self,
        remote_path: str,
        local_path: str,
        callback=None,
    ) -> None:
        """
        Download a file from remote server using SFTP.

        Args:
            remote_path: Path to file on remote server
            local_path: Destination path on local machine
            callback: Optional progress callback function

        Raises:
            FileNotFoundError: If remote file doesn't exist
            IOError: If file transfer fails
        """
        local_path = Path(local_path)

        try:
            # Check if remote file exists
            self.sftp.stat(remote_path)
        except IOError:
            raise FileNotFoundError(f"Remote file not found: {remote_path}")

        try:
            # Create local directory if needed
            local_path.parent.mkdir(parents=True, exist_ok=True)

            # Download file
            self.sftp.get(remote_path, str(local_path), callback=callback)

        except IOError as e:
            raise IOError(f"Failed to download {remote_path} to {local_path}: {str(e)}")

    def list_files(self, remote_path: str = "."):
        """
        List files in remote directory.

        Args:
            remote_path: Remote directory path (default: current directory)

        Returns:
            List of file attributes
        """
        return self.sftp.listdir_attr(remote_path)

    def exists(self, remote_path: str) -> bool:
        """Check if remote file/directory exists."""
        try:
            self.sftp.stat(remote_path)
            return True
        except IOError:
            return False

    def _create_remote_dir(self, remote_path: str) -> None:
        """
        Recursively create remote directory.

        Args:
            remote_path: Directory path to create
        """
        if not remote_path or remote_path == "/":
            return

        parent = os.path.dirname(remote_path)
        if parent and parent != remote_path:
            self._create_remote_dir(parent)

        try:
            self.sftp.mkdir(remote_path)
        except IOError:
            # Directory might already exist
            pass

    def close(self) -> None:
        """Close SFTP connection."""
        if self.sftp:
            self.sftp.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
        return False
