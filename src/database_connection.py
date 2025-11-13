"""
Database connection module.
Handles connections to various database types.
"""

import sqlite3
from pathlib import Path
from logging import getLogger

logger = getLogger("dashboard")


class DatabaseConnection:
    """Generic database connection handler."""
    
    def __init__(self, db_type="sqlite", db_path=None, **kwargs):
        """
        Initialize database connection.
        
        Args:
            db_type: Type of database ("sqlite", "mysql", "postgresql")
            db_path: Path to SQLite database file
            **kwargs: Additional connection parameters for other DB types
        """
        self.db_type = db_type
        self.connection = None
        
        if db_type == "sqlite":
            if db_path is None:
                raise ValueError("db_path required for SQLite")
            self.db_path = db_path
            self._connect_sqlite()
        elif db_type == "mysql":
            self._connect_mysql(**kwargs)
        elif db_type == "postgresql":
            self._connect_postgresql(**kwargs)
        else:
            raise ValueError(f"Unsupported database type: {db_type}")
    
    def _connect_sqlite(self):
        """Connect to SQLite database."""
        try:
            db_path = Path(self.db_path)
            if not db_path.exists():
                logger.error(f"Database file not found: {self.db_path}")
                raise FileNotFoundError(f"Database file not found: {self.db_path}")
            
            self.connection = sqlite3.connect(str(db_path))
            self.connection.row_factory = sqlite3.Row
            logger.info(f"Connected to SQLite database: {self.db_path}")
        except sqlite3.Error as e:
            logger.error(f"SQLite connection error: {e}")
            raise
    
    def _connect_mysql(self, host, user, password, database, port=3306):
        """Connect to MySQL database."""
        try:
            import mysql.connector
            self.connection = mysql.connector.connect(
                host=host,
                user=user,
                password=password,
                database=database,
                port=port
            )
            logger.info(f"Connected to MySQL database: {database}")
        except ImportError:
            logger.error("mysql-connector-python not installed")
            raise
        except Exception as e:
            logger.error(f"MySQL connection error: {e}")
            raise
    
    def _connect_postgresql(self, host, user, password, database, port=5432):
        """Connect to PostgreSQL database."""
        try:
            import psycopg2
            self.connection = psycopg2.connect(
                host=host,
                user=user,
                password=password,
                database=database,
                port=port
            )
            logger.info(f"Connected to PostgreSQL database: {database}")
        except ImportError:
            logger.error("psycopg2 not installed")
            raise
        except Exception as e:
            logger.error(f"PostgreSQL connection error: {e}")
            raise
    
    def execute_query(self, query):
        """
        Execute a SELECT query and return results.
        
        Args:
            query: SQL SELECT query string
            
        Returns:
            List of dictionaries representing rows
        """
        try:
            cursor = self.connection.cursor()
            cursor.execute(query)
            
            # Get column names
            if self.db_type == "sqlite":
                columns = [description[0] for description in cursor.description]
                rows = cursor.fetchall()
                results = [dict(zip(columns, row)) for row in rows]
            else:
                # MySQL and PostgreSQL
                columns = [description[0] for description in cursor.description]
                rows = cursor.fetchall()
                results = [dict(zip(columns, row)) for row in rows]
            
            cursor.close()
            logger.info(f"Query executed successfully. Rows returned: {len(results)}")
            return results
        
        except Exception as e:
            logger.error(f"Query execution error: {e}")
            raise
    
    def close(self):
        """Close database connection."""
        if self.connection:
            self.connection.close()
            logger.info("Database connection closed")
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
