"""Configuration loader for homelab backup system."""

import yaml
from pathlib import Path
from typing import Dict, Any

from .models import Config


class ConfigLoader:
    """
    Handles loading and validation of configuration files.

    Parameters:
        None

    Description:
        Provides methods to load configuration from YAML files and dictionaries.
        Includes validation and error handling for configuration management.
    """

    @staticmethod
    def from_file(config_path: Path) -> Config:
        """
        Load configuration from YAML file.

        Parameters:
            config_path: Path to configuration file

        Returns:
            Config: Loaded configuration object

        Raises:
            FileNotFoundError: If configuration file doesn't exist
            ValueError: If YAML is invalid or configuration is invalid
        """
        try:
            with open(config_path, "r") as f:
                config_data = yaml.safe_load(f)
                return Config(**config_data)
        except FileNotFoundError:
            raise FileNotFoundError(f"Configuration file not found: {config_path}")
        except yaml.YAMLError as e:
            raise ValueError(f"Invalid YAML in configuration file: {e}")

    @staticmethod
    def from_dict(config_dict: Dict[str, Any]) -> Config:
        """
        Load configuration from dictionary.

        Parameters:
            config_dict: Configuration dictionary

        Returns:
            Config: Loaded configuration object
        """
        return Config(**config_dict)
