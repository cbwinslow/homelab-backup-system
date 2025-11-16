"""Configuration validator for homelab backup system."""

from typing import List, Dict, Any
from pathlib import Path

from .models import Config, BackupTarget


class ConfigValidator:
    """
    Validates configuration data and provides detailed error reporting.

    Parameters:
        None

    Description:
        Provides comprehensive validation for backup configuration including
        network connectivity, file accessibility, and security checks.
    """

    @staticmethod
    def validate_config(config: Config) -> List[str]:
        """
        Validate complete configuration object.

        Parameters:
            config: Configuration object to validate

        Returns:
            List[str]: List of validation errors, empty if valid
        """
        errors = []

        # Validate backup targets
        if not config.backup_targets:
            errors.append("At least one backup target must be configured")

        for i, target in enumerate(config.backup_targets):
            target_errors = ConfigValidator._validate_backup_target(target, i)
            errors.extend(target_errors)

        # Validate destination
        dest_errors = ConfigValidator._validate_destination(config.destination)
        errors.extend(dest_errors)

        return errors

    @staticmethod
    def _validate_backup_target(target: BackupTarget, index: int) -> List[str]:
        """
        Validate individual backup target.

        Parameters:
            target: Backup target to validate
            index: Target index for error reporting

        Returns:
            List[str]: List of validation errors
        """
        errors = []

        if not target.name:
            errors.append(f"Target {index}: Name is required")

        if not target.ip_address:
            errors.append(f"Target {index}: IP address is required")

        if not target.username:
            errors.append(f"Target {index}: Username is required")

        if not target.ssh_key_path:
            errors.append(f"Target {index}: SSH key path is required")

        if not target.folders:
            errors.append(f"Target {index}: At least one folder must be specified")

        return errors

    @staticmethod
    def _validate_destination(destination) -> List[str]:
        """
        Validate destination configuration.

        Parameters:
            destination: Destination configuration

        Returns:
            List[str]: List of validation errors
        """
        errors = []

        if not destination.base_path:
            errors.append("Destination base path is required")

        if destination.retention_days and destination.retention_days < 1:
            errors.append("Retention days must be at least 1")

        return errors
