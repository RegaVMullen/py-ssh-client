"""
Configuration management for SSH client.
Handles loading and saving profiles from config files.
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional


def get_config_path() -> Path:
    """Get the path to the SSH client config file."""
    config_dir = Path.home() / ".ssh_client"
    config_dir.mkdir(exist_ok=True)
    return config_dir / "config.json"


def load_config() -> Dict[str, Any]:
    """
    Load configuration from config file.

    Returns:
        Dictionary with loaded configuration or empty dict if file doesn't exist
    """
    config_path = get_config_path()

    if not config_path.exists():
        return {"hosts": {}}

    try:
        with open(config_path, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Warning: Could not load config from {config_path}: {str(e)}")
        return {"hosts": {}}


def save_config(config: Dict[str, Any]) -> None:
    """
    Save configuration to config file.

    Args:
        config: Configuration dictionary to save
    """
    config_path = get_config_path()

    try:
        with open(config_path, "w") as f:
            json.dump(config, f, indent=2)
    except IOError as e:
        print(f"Error: Could not save config to {config_path}: {str(e)}")


def add_profile(
    name: str,
    host: str,
    username: str,
    key: Optional[str] = None,
    password: Optional[str] = None,
    port: int = 22,
) -> None:
    """
    Add or update a saved profile.

    Args:
        name: Profile name
        host: Remote host
        username: SSH username
        key: Path to SSH key (optional)
        password: SSH password (optional)
        port: SSH port (default: 22)
    """
    config = load_config()

    if "hosts" not in config:
        config["hosts"] = {}

    config["hosts"][name] = {
        "host": host,
        "username": username,
        "port": port,
    }

    if key:
        config["hosts"][name]["key"] = key

    if password:
        config["hosts"][name]["password"] = password

    save_config(config)
    print(f"Profile '{name}' saved successfully")


def remove_profile(name: str) -> None:
    """
    Remove a saved profile.

    Args:
        name: Profile name to remove
    """
    config = load_config()

    if "hosts" in config and name in config["hosts"]:
        del config["hosts"][name]
        save_config(config)
        print(f"Profile '{name}' removed")
    else:
        print(f"Profile '{name}' not found")


def list_profiles() -> None:
    """List all saved profiles."""
    config = load_config()
    profiles = config.get("hosts", {})

    if not profiles:
        print("No saved profiles found")
        return

    print("Saved SSH profiles:")
    for name, details in profiles.items():
        print(f"  {name}: {details['username']}@{details['host']}:{details.get('port', 22)}")
