#!/usr/bin/env python3
"""
Command Line Interface for the Homelab Backup System.

This module provides the main CLI entry point for the backup system.
"""

import click
import asyncio
import sys
from pathlib import Path

# Add the src directory to Python path for development
sys.path.insert(0, str(Path(__file__).parent.parent))

try:
    from homelab_backup.config.models import Config
    from homelab_backup.config.loader import ConfigLoader
    from homelab_backup.config.validator import ConfigValidator
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please run: pip install -e .")
    sys.exit(1)


@click.group()
@click.version_option(version="0.1.0", prog_name="homelab-backup")
def main():
    """
    Homelab Backup System - Comprehensive backup solution for homelab environments.

    A professional backup system with TUI, monitoring, and enterprise features.
    """
    pass


@main.command()
@click.option(
    "--config",
    "-c",
    default="config/backup_config.yaml",
    help="Path to configuration file",
)
@click.option(
    "--validate-only",
    "-v",
    is_flag=True,
    help="Only validate configuration, do not run backup",
)
def run(config: str, validate_only: bool):
    """Run the backup process."""
    click.echo(f"🚀 Starting Homelab Backup System")
    click.echo(f"📁 Config file: {config}")

    if validate_only:
        click.echo("🔍 Validating configuration only...")

    try:
        # Load configuration
        if Path(config).exists():
            backup_config = ConfigLoader.from_file(Path(config))
            click.echo("✅ Configuration loaded successfully")
            click.echo(f"📊 Found {len(backup_config.backup_targets)} backup targets")
        else:
            click.echo(f"❌ Configuration file not found: {config}")
            click.echo("Please create a configuration file first.")
            sys.exit(1)

        if validate_only:
            click.echo("✅ Configuration validation complete")
            return

        # TODO: Implement actual backup logic
        click.echo("🔄 Backup functionality will be implemented in the next phase")

    except Exception as e:
        click.echo(f"❌ Error: {e}")
        sys.exit(1)


@main.command()
@click.option(
    "--config",
    "-c",
    default="config/backup_config.yaml",
    help="Path to configuration file",
)
def validate(config: str):
    """Validate backup configuration."""
    click.echo(f"🔍 Validating configuration: {config}")

    try:
        if not Path(config).exists():
            click.echo(f"❌ Configuration file not found: {config}")
            sys.exit(1)

        backup_config = ConfigLoader.from_file(Path(config))
        click.echo("✅ Configuration is valid")
        click.echo(f"📊 Backup targets: {len(backup_config.backup_targets)}")

        for target in backup_config.backup_targets:
            click.echo(f"  - {target.name}: {target.ip_address}")

    except Exception as e:
        click.echo(f"❌ Validation failed: {e}")
        sys.exit(1)


@main.command()
def status():
    """Show system status."""
    click.echo("📊 System Status")
    click.echo("🔧 Backup functionality: Coming soon")
    click.echo("📈 Monitoring: Coming soon")
    click.echo("🎨 TUI: Coming soon")


@main.command()
def init():
    """Initialize a new backup configuration."""
    click.echo("🔧 Initializing backup configuration...")

    config_dir = Path("config")
    config_dir.mkdir(exist_ok=True)

    sample_config = """# Homelab Backup System Configuration

backup_targets:
  - name: "workstation"
    ip_address: "192.168.1.100"
    username: "backup_user"
    ssh_key_path: "~/.ssh/backup_key"
    folders:
      - "/home/user/Documents"
      - "/home/user/Projects"
    exclude_patterns:
      - "*.tmp"
      - "*.log"
      - ".git/*"

destination:
  base_path: "/backups/homelab"
  compression: true
  encryption: true

performance:
  max_concurrent_transfers: 5
  chunk_size: "64MB"
  use_gpu_acceleration: false

monitoring:
  prometheus_port: 9090
  grafana_dashboards: true
  log_level: "INFO"
"""

    config_file = config_dir / "backup_config.yaml"
    if not config_file.exists():
        config_file.write_text(sample_config)
        click.echo(f"✅ Sample configuration created: {config_file}")
        click.echo("Please edit the configuration file with your specific settings.")
    else:
        click.echo(f"⚠️  Configuration file already exists: {config_file}")


if __name__ == "__main__":
    main()
