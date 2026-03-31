# py-ssh-client

A clean, Pythonic SSH client utility for executing remote commands and transferring files over SFTP.

## Features

- 🔐 **Remote Command Execution** - Execute commands on remote servers and capture output
- 📁 **File Transfer** - Upload and download files using SFTP
- 🔑 **Flexible Authentication** - Supports SSH keys and password authentication
- 💻 **Simple CLI** - Easy-to-use command-line interface
- 📦 **Pure Python** - Built with paramiko, no external dependencies

## Installation

```bash
git clone https://github.com/RegaVMullen/py-ssh-client.git
cd py-ssh-client
pip install -r requirements.txt
```

## Quick Start

### Execute a Remote Command

```bash
python -m ssh_client execute \
    --host example.com \
    --username user \
    --key ~/.ssh/id_rsa \
    --command "ls -la"
```

### Upload a File

```bash
python -m ssh_client upload \
    --host example.com \
    --username user \
    --key ~/.ssh/id_rsa \
    --local /path/to/file \
    --remote /remote/path/file
```

### Download a File

```bash
python -m ssh_client download \
    --host example.com \
    --username user \
    --key ~/.ssh/id_rsa \
    --remote /remote/path/file \
    --local /local/path/file
```

## Configuration

You can create a config file at `~/.ssh_client/config.json`:

```json
{
  "hosts": {
    "prod": {
      "host": "prod.example.com",
      "username": "deploy",
      "key": "~/.ssh/id_rsa",
      "port": 22
    }
  }
}
```

Then use it with the `--profile` argument:

```bash
python -m ssh_client execute --profile prod --command "whoami"
```

## Usage

```
python -m ssh_client [COMMAND] [OPTIONS]

Commands:
  execute    Execute a remote command
  upload     Upload a file to remote server
  download   Download a file from remote server

Options:
  --host HOST                 Remote host address
  --port PORT                 SSH port (default: 22)
  --username USERNAME         SSH username
  --password PASSWORD         SSH password
  --key KEY_PATH              Path to SSH private key
  --timeout TIMEOUT           Connection timeout in seconds (default: 10)
  --profile PROFILE_NAME      Use a saved profile from config
  --local PATH                Local file path
  --remote PATH               Remote file path
  --command CMD               Command to execute
```

## Project Structure

```
py-ssh-client/
├── ssh_client/
│   ├── __init__.py
│   ├── __main__.py           # CLI entry point
│   ├── client.py             # Core SSH client class
│   ├── sftp.py               # SFTP file transfer
│   └── config.py             # Configuration management
├── tests/
│   ├── __init__.py
│   ├── test_client.py
│   ├── test_sftp.py
│   └── test_config.py
├── requirements.txt
├── setup.py
└── README.md
```

## How It Works

### SSH Connection Management

The `SSHClient` class handles all connection details:
- Supports both RSA/ED25519 keys and password authentication
- Automatic connection pooling and cleanup
- Configurable timeouts and retry logic

### Remote Command Execution

Commands are executed using SSH channel and output is streamed in real-time with proper encoding handling.

### SFTP File Transfer

The SFTP module uses paramiko's SFTPClient for reliable file transfer with:
- Progress tracking capability
- Support for binary and text files
- Automatic directory creation on upload

## Security Considerations

- Never hardcode credentials in scripts or config files
- Use SSH keys instead of passwords when possible
- Restrict permissions on SSH private keys (chmod 600)
- Use SSH agent forwarding for enhanced security
- Consider SSH key passphrases for additional protection

## Contributing

Feel free to submit issues or pull requests.

## License

MIT License - See LICENSE file for details
