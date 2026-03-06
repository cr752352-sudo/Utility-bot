"""
Utility functions for Utility-bot.
"""
import os
from typing import Optional, Any, Dict, List, Union, Callable
import logging

logger = logging.getLogger('utility-bot')

def get_env(key: str, default: Optional[str] = None) -> Optional[str]:
    """Get an environment variable safely.
    
    Args:
        key: The environment variable key.
        default: Default value if the key doesn't exist.
        
    Returns:
        The environment variable value or default.
    """
    return os.getenv(key, default)

def ensure_directory(directory_path: str) -> bool:
    """Ensure a directory exists, creating it if necessary.
    
    Args:
        directory_path: Path to the directory.
        
    Returns:
        bool: True if successful, False if failed.
    """
    try:
        if not os.path.exists(directory_path):
            os.makedirs(directory_path)
            logger.info(f"Created directory: {directory_path}")
        return True
    except Exception as e:
        logger.error(f"Failed to create directory {directory_path}: {e}")
        return False

def safe_cast(val: Any, to_type: Callable, default: Any = None) -> Any:
    """Safely cast a value to a specified type.
    
    Args:
        val: The value to cast.
        to_type: The type to cast to (int, float, etc.).
        default: Default value if casting fails.
        
    Returns:
        The casted value or default.
    """
    try:
        return to_type(val)
    except (ValueError, TypeError):
        return default