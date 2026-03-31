"""
Core SSH client implementation using paramiko.
Handles SSH connections, authentication, and remote command execution.
"""

import paramiko
import sys
from typing import Optional, Tuple


class SSHClient:
    """
    A wrapper around paramiko's SSH client with simplified connection management
    and command execution.
    """

    def __init__(
        self,
        host: str,
        username: str,
        port: int = 22,
        timeout: int = 10,
        key_path: Optional[str] = None,
        password: Optional[str] = None,
    ):
        """
        Initialize SSH client with connection parameters.

        Args:
            host: Remote server hostname or IP address
            username: SSH username
            port: SSH port (default: 22)
            timeout: Connection timeout in seconds (default: 10)
            key_path: Path to SSH private key file
            password: SSH password (used if key_path not provided)

        Raises:
            ValueError: If neither key_path nor password is provided
        """
        if not key_path and not password:
            raise ValueError("Either key_path or password must be provided")

        self.host = host
        self.username = username
        self.port = port
        self.timeout = timeout
        self.key_path = key_path
        self.password = password
        self.client = None

    def connect(self) -> None:
        """
        Establish SSH connection to remote server.

        Raises:
            paramiko.AuthenticationException: If authentication fails
            paramiko.SSHException: If connection fails
        """
        self.client = paramiko.SSHClient()
        # Automatically add server's host key (for demo purposes)
        # In production, verify keys properly
        self.client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

        try:
            if self.key_path:
                # Connect using SSH key
                self.client.connect(
                    hostname=self.host,
                    port=self.port,
                    username=self.username,
                    key_filename=self.key_path,
                    timeout=self.timeout,
                    look_for_keys=True,
                    allow_agent=True,
                )
            else:
                # Connect using password
                self.client.connect(
                    hostname=self.host,
                    port=self.port,
                    username=self.username,
                    password=self.password,
                    timeout=self.timeout,
                )
        except paramiko.AuthenticationException as e:
            raise paramiko.AuthenticationException(
                f"Authentication failed for {self.username}@{self.host}: {str(e)}"
            )
        except paramiko.SSHException as e:
            raise paramiko.SSHException(
                f"SSH connection failed to {self.host}: {str(e)}"
            )

    def execute(self, command: str) -> Tuple[str, str, int]:
        """
        Execute a command on the remote server.

        Args:
            command: Command to execute on remote server

        Returns:
            Tuple of (stdout, stderr, exit_code)

        Raises:
            RuntimeError: If not connected to server
            paramiko.SSHException: If command execution fails
        """
        if not self.client:
            raise RuntimeError("Not connected to SSH server. Call connect() first.")

        try:
            stdin, stdout, stderr = self.client.exec_command(command)
            output = stdout.read().decode("utf-8")
            error = stderr.read().decode("utf-8")
            exit_code = stdout.channel.recv_exit_status()

            return output, error, exit_code
        except paramiko.SSHException as e:
            raise paramiko.SSHException(f"Command execution failed: {str(e)}")

    def disconnect(self) -> None:
        """Close SSH connection."""
        if self.client:
            self.client.close()
            self.client = None

    def __enter__(self):
        """Context manager entry."""
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.disconnect()
        return False
