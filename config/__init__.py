"""
Configuration Package

This package contains configuration files and utilities.
"""

from pathlib import Path

import yaml


def get_rulebook_path() -> Path:
    """Get the path to the planning rulebook."""
    return Path(__file__).parent / "planning_rulebook.yml"


def load_planning_rulebook() -> dict:
    """Load and return the planning rulebook configuration."""
    rulebook_path = get_rulebook_path()
    
    if not rulebook_path.exists():
        raise FileNotFoundError(f"Planning rulebook not found at: {rulebook_path}")
    
    with open(rulebook_path, encoding="utf-8") as f:
        return yaml.safe_load(f)


__all__ = ["get_rulebook_path", "load_planning_rulebook"]
