"""
Database configuration module.
Supports SQLite and other databases.
"""

import os
from pathlib import Path

class DatabaseConfig:
    """Database connection configuration."""
    
    # SQLite (default for demo)
    DB_TYPE = "sqlite"
    DB_PATH = os.path.join(Path(__file__).parent.parent, "Chinook.db")
    
    # For other databases (MySQL, PostgreSQL, etc.)
    # Uncomment and configure as needed:
    # DB_TYPE = "mysql"
    # DB_HOST = "localhost"
    # DB_PORT = 3306
    # DB_USER = "root"
    # DB_PASSWORD = "password"
    # DB_NAME = "database_name"
    
    # Connection pool settings
    POOL_SIZE = 10
    MAX_OVERFLOW = 20
    POOL_RECYCLE = 3600  # Recycle connections after 1 hour
    
    @staticmethod
    def get_connection_string():
        """Generate connection string based on DB_TYPE."""
        if DatabaseConfig.DB_TYPE == "sqlite":
            return f"sqlite:///{DatabaseConfig.DB_PATH}"
        elif DatabaseConfig.DB_TYPE == "mysql":
            return (f"mysql+pymysql://{DatabaseConfig.DB_USER}:"
                    f"{DatabaseConfig.DB_PASSWORD}@{DatabaseConfig.DB_HOST}:"
                    f"{DatabaseConfig.DB_PORT}/{DatabaseConfig.DB_NAME}")
        elif DatabaseConfig.DB_TYPE == "postgresql":
            return (f"postgresql://{DatabaseConfig.DB_USER}:"
                    f"{DatabaseConfig.DB_PASSWORD}@{DatabaseConfig.DB_HOST}:"
                    f"{DatabaseConfig.DB_PORT}/{DatabaseConfig.DB_NAME}")
        else:
            raise ValueError(f"Unsupported DB_TYPE: {DatabaseConfig.DB_TYPE}")
