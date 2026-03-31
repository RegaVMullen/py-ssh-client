"""
Command-line interface entry point for py-ssh-client.
Provides CLI commands for SSH operations.
"""

import sys
import argparse
from pathlib import Path
from typing import Optional
import json

from .client import SSHClient
from .sftp import SFTPClient
from .config import load_config


def execute_command(args) -> int:
    """Execute a remote command via SSH."""
    try:
        # Use profile or build connection from args
        if args.profile:
            config = load_config()
            profile = config.get("hosts", {}).get(args.profile)
            if not profile:
                print(f"Error: Profile '{args.profile}' not found in config")
                return 1
            host = profile.get("host")
            username = profile.get("username")
            key_path = profile.get("key")
            password = profile.get("password")
            port = profile.get("port", 22)
        else:
            host = args.host
            username = args.username
            key_path = args.key
            password = args.password
            port = args.port

        if not host or not username:
            print("Error: --host and --username required")
            return 1

        if not args.command:
            print("Error: --command required")
            return 1

        # Execute command
        with SSHClient(
            host=host,
            username=username,
            port=port,
            key_path=key_path,
            password=password,
            timeout=args.timeout,
        ) as ssh:
            stdout, stderr, exit_code = ssh.execute(args.command)

            if stdout:
                print(stdout, end="")
            if stderr:
                print(stderr, end="", file=sys.stderr)

            return exit_code

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


def upload_file(args) -> int:
    """Upload a file to remote server."""
    try:
        if not args.local or not args.remote:
            print("Error: --local and --remote paths required")
            return 1

        # Use profile or build connection from args
        if args.profile:
            config = load_config()
            profile = config.get("hosts", {}).get(args.profile)
            if not profile:
                print(f"Error: Profile '{args.profile}' not found in config")
                return 1
            host = profile.get("host")
            username = profile.get("username")
            key_path = profile.get("key")
            password = profile.get("password")
            port = profile.get("port", 22)
        else:
            host = args.host
            username = args.username
            key_path = args.key
            password = args.password
            port = args.port

        if not host or not username:
            print("Error: --host and --username required")
            return 1

        with SSHClient(
            host=host,
            username=username,
            port=port,
            key_path=key_path,
            password=password,
            timeout=args.timeout,
        ) as ssh:
            sftp = SFTPClient(ssh)
            sftp.upload(args.local, args.remote)
            sftp.close()
            print(f"Successfully uploaded {args.local} to {args.remote}")
            return 0

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


def download_file(args) -> int:
    """Download a file from remote server."""
    try:
        if not args.local or not args.remote:
            print("Error: --local and --remote paths required")
            return 1

        # Use profile or build connection from args
        if args.profile:
            config = load_config()
            profile = config.get("hosts", {}).get(args.profile)
            if not profile:
                print(f"Error: Profile '{args.profile}' not found in config")
                return 1
            host = profile.get("host")
            username = profile.get("username")
            key_path = profile.get("key")
            password = profile.get("password")
            port = profile.get("port", 22)
        else:
            host = args.host
            username = args.username
            key_path = args.key
            password = args.password
            port = args.port

        if not host or not username:
            print("Error: --host and --username required")
            return 1

        with SSHClient(
            host=host,
            username=username,
            port=port,
            key_path=key_path,
            password=password,
            timeout=args.timeout,
        ) as ssh:
            sftp = SFTPClient(ssh)
            sftp.download(args.remote, args.local)
            sftp.close()
            print(f"Successfully downloaded {args.remote} to {args.local}")
            return 0

    except Exception as e:
        print(f"Error: {str(e)}", file=sys.stderr)
        return 1


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="py-ssh-client: SSH client for remote commands and file transfer"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Execute command
    execute_parser = subparsers.add_parser("execute", help="Execute remote command")
    execute_parser.add_argument("--host", help="Remote host")
    execute_parser.add_argument("--username", help="SSH username")
    execute_parser.add_argument("--password", help="SSH password")
    execute_parser.add_argument("--key", help="Path to SSH private key")
    execute_parser.add_argument("--port", type=int, default=22, help="SSH port")
    execute_parser.add_argument("--timeout", type=int, default=10, help="Connection timeout")
    execute_parser.add_argument("--profile", help="Use saved profile from config")
    execute_parser.add_argument("--command", required=True, help="Command to execute")
    execute_parser.set_defaults(func=execute_command)

    # Upload file
    upload_parser = subparsers.add_parser("upload", help="Upload file to remote server")
    upload_parser.add_argument("--host", help="Remote host")
    upload_parser.add_argument("--username", help="SSH username")
    upload_parser.add_argument("--password", help="SSH password")
    upload_parser.add_argument("--key", help="Path to SSH private key")
    upload_parser.add_argument("--port", type=int, default=22, help="SSH port")
    upload_parser.add_argument("--timeout", type=int, default=10, help="Connection timeout")
    upload_parser.add_argument("--profile", help="Use saved profile from config")
    upload_parser.add_argument("--local", required=True, help="Local file path")
    upload_parser.add_argument("--remote", required=True, help="Remote file path")
    upload_parser.set_defaults(func=upload_file)

    # Download file
    download_parser = subparsers.add_parser("download", help="Download file from remote server")
    download_parser.add_argument("--host", help="Remote host")
    download_parser.add_argument("--username", help="SSH username")
    download_parser.add_argument("--password", help="SSH password")
    download_parser.add_argument("--key", help="Path to SSH private key")
    download_parser.add_argument("--port", type=int, default=22, help="SSH port")
    download_parser.add_argument("--timeout", type=int, default=10, help="Connection timeout")
    download_parser.add_argument("--profile", help="Use saved profile from config")
    download_parser.add_argument("--local", required=True, help="Local file path")
    download_parser.add_argument("--remote", required=True, help="Remote file path")
    download_parser.set_defaults(func=download_file)

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 1

    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
