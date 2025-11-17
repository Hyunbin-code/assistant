"""
Configuration management for Context-Aware Assistant
설정 관리
"""

import os
from pathlib import Path
from typing import Any, Dict, Optional

import yaml
from dotenv import load_dotenv


class Config:
    """
    Configuration manager that loads settings from:
    1. config.yaml
    2. .env file
    3. Environment variables
    """

    def __init__(self, config_path: Optional[Path] = None):
        """
        Initialize configuration

        Args:
            config_path: Path to config.yaml file
        """
        # Load environment variables from .env
        load_dotenv()

        # Default config path
        if config_path is None:
            config_path = Path("config/config.yaml")

        self.config_path = config_path
        self._config: Dict[str, Any] = {}

        # Load configuration
        self._load_config()

    def _load_config(self) -> None:
        """Load configuration from YAML file"""
        if not self.config_path.exists():
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

        with open(self.config_path, "r", encoding="utf-8") as f:
            self._config = yaml.safe_load(f) or {}

        # Substitute environment variables
        self._substitute_env_vars(self._config)

    def _substitute_env_vars(self, config: Dict[str, Any]) -> None:
        """
        Recursively substitute environment variables in config
        Format: ${VAR_NAME} or ${VAR_NAME:default_value}
        """
        for key, value in config.items():
            if isinstance(value, dict):
                self._substitute_env_vars(value)
            elif isinstance(value, str) and value.startswith("${") and value.endswith("}"):
                # Extract variable name and optional default
                var_expr = value[2:-1]  # Remove ${ and }

                if ":" in var_expr:
                    var_name, default = var_expr.split(":", 1)
                else:
                    var_name, default = var_expr, None

                # Get from environment
                config[key] = os.getenv(var_name, default)

    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value using dot notation

        Args:
            key: Configuration key (e.g., "llm.model")
            default: Default value if key not found

        Returns:
            Configuration value
        """
        keys = key.split(".")
        value = self._config

        for k in keys:
            if isinstance(value, dict):
                value = value.get(k)
                if value is None:
                    return default
            else:
                return default

        return value

    def __getitem__(self, key: str) -> Any:
        """Allow dictionary-style access"""
        return self.get(key)

    def __contains__(self, key: str) -> bool:
        """Check if key exists"""
        return self.get(key) is not None

    @property
    def context(self) -> Dict[str, Any]:
        """Get context manager configuration"""
        return self._config.get("context", {})

    @property
    def llm(self) -> Dict[str, Any]:
        """Get LLM configuration"""
        return self._config.get("llm", {})

    @property
    def voice(self) -> Dict[str, Any]:
        """Get voice interface configuration"""
        return self._config.get("voice", {})

    @property
    def api(self) -> Dict[str, Any]:
        """Get API server configuration"""
        return self._config.get("api", {})

    @property
    def privacy(self) -> Dict[str, Any]:
        """Get privacy configuration"""
        return self._config.get("privacy", {})

    @property
    def storage(self) -> Dict[str, Any]:
        """Get storage configuration"""
        return self._config.get("storage", {})

    def reload(self) -> None:
        """Reload configuration from file"""
        self._load_config()


# Global configuration instance
_config: Optional[Config] = None


def get_config(config_path: Optional[Path] = None) -> Config:
    """
    Get global configuration instance

    Args:
        config_path: Path to config file (only used on first call)

    Returns:
        Config instance
    """
    global _config
    if _config is None:
        _config = Config(config_path)
    return _config
