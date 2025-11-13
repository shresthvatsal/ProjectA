"""
Query executor module.
Executes queries and saves results to CSV.
"""

import json
import csv
from pathlib import Path
from logging import getLogger
from .database_connection import DatabaseConnection

logger = getLogger("dashboard")


class QueryExecutor:
    """Executes SQL queries and saves results."""
    
    def __init__(self, db_connection):
        """
        Initialize query executor.
        
        Args:
            db_connection: DatabaseConnection instance
        """
        self.db = db_connection
        self.results = {}
    
    def execute_query(self, query_name, query_sql):
        """
        Execute a single query.
        
        Args:
            query_name: Identifier for the query
            query_sql: SQL query string
            
        Returns:
            List of dictionaries (query results)
        """
        try:
            logger.info(f"Executing query: {query_name}")
            results = self.db.execute_query(query_sql)
            self.results[query_name] = results
            logger.info(f"Query '{query_name}' completed. Records: {len(results)}")
            return results
        except Exception as e:
            logger.error(f"Error executing query '{query_name}': {e}")
            raise
    
    def save_to_csv(self, query_name, output_path):
        """
        Save query results to CSV file.
        
        Args:
            query_name: Identifier for the query
            output_path: Path to save CSV file
            
        Returns:
            Path to saved file
        """
        try:
            if query_name not in self.results:
                raise ValueError(f"No results found for query: {query_name}")
            
            results = self.results[query_name]
            if not results:
                logger.warning(f"No data to save for query: {query_name}")
                return None
            
            # Ensure output directory exists
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Get column names from first result
            fieldnames = list(results[0].keys())
            
            # Write to CSV
            with open(output_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(results)
            
            logger.info(f"Saved results for '{query_name}' to {output_path}")
            return str(output_path)
        
        except Exception as e:
            logger.error(f"Error saving CSV for '{query_name}': {e}")
            raise
    
    def load_from_csv(self, csv_path):
        """
        Load results from CSV file.
        
        Args:
            csv_path: Path to CSV file
            
        Returns:
            List of dictionaries
        """
        try:
            csv_path = Path(csv_path)
            if not csv_path.exists():
                raise FileNotFoundError(f"CSV file not found: {csv_path}")
            
            results = []
            with open(csv_path, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                for row in reader:
                    results.append(row)
            
            logger.info(f"Loaded {len(results)} records from {csv_path}")
            return results
        
        except Exception as e:
            logger.error(f"Error loading CSV from '{csv_path}': {e}")
            raise
    
    def execute_and_save(self, query_name, query_sql, output_dir):
        """
        Execute query and save results in one step.
        
        Args:
            query_name: Identifier for the query
            query_sql: SQL query string
            output_dir: Directory to save CSV
            
        Returns:
            Path to saved CSV file
        """
        try:
            results = self.execute_query(query_name, query_sql)
            
            csv_path = Path(output_dir) / f"{query_name}.csv"
            return self.save_to_csv(query_name, csv_path)
        
        except Exception as e:
            logger.error(f"Error in execute_and_save for '{query_name}': {e}")
            raise
