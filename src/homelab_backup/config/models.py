"""Configuration models for homelab backup system."""

from pydantic import BaseModel, Field, validator
from typing import List, Optional
from pathlib import Path
import re


class BackupTarget(BaseModel):
    """
    Configuration model for a backup target machine.

    Parameters:
        name: Human-readable name for the backup target
        ip_address: IP address or hostname of the target machine
        username: SSH username for connection
        ssh_key_path: Path to SSH private key file
        folders: List of folder paths to backup
        exclude_patterns: List of patterns to exclude from backup
        port: SSH port number (default: 22)

    Description:
        Defines a single backup target with connection details and backup specifications.
        Used to configure which directories to backup from which machines.
    """

    name: str = Field(..., description="Human-readable name for the backup target")
    ip_address: str = Field(
        ..., description="IP address or hostname of the target machine"
    )
    username: str = Field(..., description="SSH username for connection")
    ssh_key_path: str = Field(..., description="Path to SSH private key file")
    folders: List[str] = Field(..., description="List of folder paths to backup")
    exclude_patterns: Optional[List[str]] = Field(
        default_factory=list, description="List of patterns to exclude from backup"
    )
    port: int = Field(default=22, ge=1, le=65535, description="SSH port number")

    @validator("ip_address")
    def validate_ip_address(cls, v):
        """Validate IP address or hostname format."""
        # Simple validation for common patterns
        if not v or len(v.strip()) == 0:
            raise ValueError("IP address cannot be empty")

        # Basic IP pattern check
        ip_parts = v.split(".")
        if len(ip_parts) == 4 and all(part.isdigit() for part in ip_parts):
            # Validate each octet is 0-255
            for part in ip_parts:
                if int(part) > 255:
                    raise ValueError(f"Invalid IP address octet: {part}")
            return v

        # Basic hostname pattern check
        if re.match(r"^[a-zA-Z0-9.-]+$", v):
            return v

        # If it doesn't match basic patterns, still accept for now
        # TODO: Implement more robust validation
        return v


class DestinationConfig(BaseModel):
    """
    Configuration for backup destination settings.

    Parameters:
        base_path: Base directory path for storing backups
        compression: Enable compression for backups
        encryption: Enable encryption for sensitive data
        retention_days: Number of days to retain backups

    Description:
        Defines where and how backups are stored on the destination server.
    """

    base_path: str = Field(..., description="Base directory path for storing backups")
    compression: bool = Field(
        default=True, description="Enable compression for backups"
    )
    encryption: bool = Field(
        default=True, description="Enable encryption for sensitive data"
    )
    retention_days: Optional[int] = Field(
        default=30, ge=1, description="Number of days to retain backups"
    )

    @validator("base_path")
    def validate_base_path(cls, v):
        """Validate base path format."""
        if not v.startswith("/"):
            raise ValueError("Base path must be an absolute path")
        return v


class PerformanceConfig(BaseModel):
    """
    Performance optimization settings.

    Parameters:
        max_concurrent_transfers: Maximum concurrent file transfers
        chunk_size: Size of chunks for file transfer
        use_gpu_acceleration: Enable GPU acceleration

    Description:
        Defines performance tuning parameters for backup operations.
    """

    max_concurrent_transfers: int = Field(
        default=5, ge=1, le=20, description="Maximum concurrent file transfers"
    )
    chunk_size: str = Field(
        default="64MB", description="Size of chunks for file transfer"
    )
    use_gpu_acceleration: bool = Field(
        default=False, description="Enable GPU acceleration"
    )

    @validator("chunk_size")
    def validate_chunk_size(cls, v):
        """Validate chunk size format."""
        pattern = r"^\d+[KMGT]?B$"
        if not re.match(pattern, v):
            raise ValueError(f"Invalid chunk size format: {v}")
        return v


class MonitoringConfig(BaseModel):
    """
    Monitoring and observability settings.

    Parameters:
        prometheus_port: Port for Prometheus metrics server
        grafana_dashboards: Enable Grafana dashboard generation
        log_level: Logging level for the system

    Description:
        Defines monitoring and observability configuration.
    """

    prometheus_port: int = Field(
        default=9090,
        ge=1024,
        le=65535,
        description="Port for Prometheus metrics server",
    )
    grafana_dashboards: bool = Field(
        default=True, description="Enable Grafana dashboard generation"
    )
    log_level: str = Field(default="INFO", description="Logging level for the system")

    @validator("log_level")
    def validate_log_level(cls, v):
        """Validate log level."""
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"Invalid log level: {v}")
        return v


class Config(BaseModel):
    """
    Main configuration model for homelab backup system.

    Parameters:
        backup_targets: List of backup target configurations
        destination: Destination configuration
        performance: Performance optimization settings
        monitoring: Monitoring and observability settings

    Description:
        Root configuration that encompasses all system settings.
    """

    backup_targets: List[BackupTarget] = Field(
        ..., description="List of backup target configurations"
    )
    destination: DestinationConfig = Field(..., description="Destination configuration")
    performance: Optional[PerformanceConfig] = Field(
        default_factory=PerformanceConfig,
        description="Performance optimization settings",
    )
    monitoring: Optional[MonitoringConfig] = Field(
        default_factory=MonitoringConfig,
        description="Monitoring and observability settings",
    )
