"""
Main orchestration module.
Coordinates the entire pipeline: query execution, anomaly detection, graph generation, and dashboard building.
"""

import json
import sys
from pathlib import Path
from logging import getLogger
from datetime import datetime

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent / "src"))
sys.path.insert(0, str(Path(__file__).parent / "config"))

from config.database_config import DatabaseConfig
from config.logging_config import setup_logging
from config.metrics_config import METRICS

from src.database_connection import DatabaseConnection
from src.query_executor import QueryExecutor
from src.anomaly_detector import AnomalyDetector
from src.graph_generator import GraphGenerator
from src.html_builder import HTMLBuilder


class DashboardOrchestrator:
    """Orchestrates the entire dashboard pipeline."""
    
    def __init__(self, db_config=None, log_level=20):
        """
        Initialize the orchestrator.
        
        Args:
            db_config: DatabaseConfig instance (uses default if None)
            log_level: Logging level (default: INFO)
        """
        self.logger = setup_logging(log_level=log_level)
        self.db_config = db_config or DatabaseConfig()
        self.db_connection = None
        self.query_executor = None
        self.graph_generator = GraphGenerator(output_dir="outputs/graphs")
        self.html_builder = HTMLBuilder(dashboard_title="Data Monitoring Dashboard")
        
        self.project_root = Path(__file__).parent
        self.output_dir = self.project_root / "outputs"
        self.csv_dir = self.output_dir / "csv"
        
        # Statistics tracking
        self.stats = {
            "queries_executed": 0,
            "graphs_generated": 0,
            "anomalies_detected": 0,
            "errors": 0
        }
    
    def initialize(self):
        """Initialize database connection and query executor."""
        try:
            self.logger.info("Initializing dashboard...")
            
            # Create output directories
            self.csv_dir.mkdir(parents=True, exist_ok=True)
            self.output_dir.mkdir(parents=True, exist_ok=True)
            
            # Connect to database
            if self.db_config.DB_TYPE == "sqlite":
                self.db_connection = DatabaseConnection(
                    db_type="sqlite",
                    db_path=self.db_config.DB_PATH
                )
            else:
                self.logger.warning("Non-SQLite database not yet configured")
            
            self.query_executor = QueryExecutor(self.db_connection)
            self.logger.info("Dashboard initialization complete")
            return True
        
        except Exception as e:
            self.logger.error(f"Initialization failed: {e}")
            self.stats["errors"] += 1
            return False
    
    def load_queries_config(self):
        """Load query configuration from JSON file."""
        try:
            config_path = self.project_root / "queries" / "metrics_queries.json"
            
            if not config_path.exists():
                self.logger.error(f"Queries config not found: {config_path}")
                return {}
            
            with open(config_path, 'r', encoding='utf-8') as f:
                queries_config = json.load(f)
            
            self.logger.info(f"Loaded {len(queries_config)} queries from config")
            return queries_config
        
        except Exception as e:
            self.logger.error(f"Error loading queries config: {e}")
            self.stats["errors"] += 1
            return {}
    
    def process_metric(self, metric_key, metric_config, query_sql):
        """
        Process a single metric: execute query, detect anomalies, generate graph.
        
        Args:
            metric_key: Identifier for the metric
            metric_config: Configuration dictionary from METRICS
            query_sql: SQL query string
            
        Returns:
            Tuple (success, graph_html, anomaly_info)
        """
        try:
            self.logger.info(f"Processing metric: {metric_key}")
            
            # Execute query and save to CSV
            csv_path = self.query_executor.execute_and_save(
                metric_key,
                query_sql,
                str(self.csv_dir)
            )
            self.stats["queries_executed"] += 1
            
            # Load results
            results = self.query_executor.load_from_csv(csv_path)
            
            if not results:
                self.logger.warning(f"No results for metric: {metric_key}")
                return False, None, None
            
            # Detect anomalies
            anomaly_info = None
            y_col = metric_config.get("y_axis")
            
            if metric_config.get("anomaly_detection", {}).get("enabled"):
                try:
                    # Extract numeric values
                    y_values = []
                    for row in results:
                        try:
                            val = float(row[y_col])
                            y_values.append(val)
                        except (ValueError, KeyError):
                            pass
                    
                    if y_values:
                        anomaly_config = metric_config["anomaly_detection"]
                        anomaly_info = AnomalyDetector.detect(
                            y_values,
                            method=anomaly_config.get("method", "zscore"),
                            threshold=anomaly_config.get("threshold", 2.0),
                            min_data_points=anomaly_config.get("min_data_points", 3)
                        )
                        
                        if anomaly_info.get("anomalies"):
                            self.stats["anomalies_detected"] += len(anomaly_info["anomalies"])
                            self.logger.warning(f"Anomalies found in {metric_key}: {anomaly_info['message']}")
                            # Check for large percent deviations and notify
                            try:
                                # If query returned avg_load column, compute percent deviations
                                if results and 'avg_load' in results[0]:
                                    alerts = []
                                    for a in anomaly_info.get('anomalies', []):
                                        idx = a['index']
                                        try:
                                            val = float(results[idx].get(metric_config.get('y_axis')))
                                            avg = float(results[idx].get('avg_load'))
                                            if avg > 0:
                                                pct = abs(val - avg) / avg * 100.0
                                            else:
                                                pct = 100.0
                                        except Exception:
                                            pct = None

                                        if pct is not None and pct >= metric_config.get('deviation_alert_pct', 100):
                                            alerts.append({
                                                'index': idx,
                                                'value': val,
                                                'avg': avg,
                                                'pct': round(pct, 2)
                                            })

                                    if alerts:
                                        self._notify(metric_key, metric_config, alerts)
                            except Exception as _:
                                pass
                
                except Exception as e:
                    self.logger.error(f"Error detecting anomalies for {metric_key}: {e}")
            
            # Generate graph
            viz = metric_config.get("visualization", {})
            chart_type = metric_config.get("chart_type", "line")
            
            if chart_type == "line":
                fig = self.graph_generator.create_line_chart(
                    results,
                    metric_config.get("x_axis"),
                    metric_config.get("y_axis"),
                    title=viz.get("title", ""),
                    x_label=viz.get("x_label", ""),
                    y_label=viz.get("y_label", ""),
                    height=viz.get("height", 500),
                    width=viz.get("width", 1000),
                    anomalies=anomaly_info,
                    y2_col='avg_load'
                )
            elif chart_type == "bar":
                fig = self.graph_generator.create_bar_chart(
                    results,
                    metric_config.get("x_axis"),
                    metric_config.get("y_axis"),
                    title=viz.get("title", ""),
                    x_label=viz.get("x_label", ""),
                    y_label=viz.get("y_label", ""),
                    height=viz.get("height", 500),
                    width=viz.get("width", 1000),
                    anomalies=anomaly_info
                )
            else:
                self.logger.warning(f"Unknown chart type: {chart_type}")
                return False, None, None
            
            # Save graph HTML
            self.graph_generator.save_html(fig, metric_key)
            self.stats["graphs_generated"] += 1
            
            # Get HTML string for embedding
            graph_html = self.graph_generator.get_html_string(fig, include_plotlyjs=False)
            
            self.logger.info(f"Metric {metric_key} processed successfully")
            return True, graph_html, anomaly_info
        
        except Exception as e:
            self.logger.error(f"Error processing metric {metric_key}: {e}")
            self.stats["errors"] += 1
            return False, None, None
    
    def run(self, metric_keys=None):
        """
        Run the complete dashboard pipeline.
        
        Args:
            metric_keys: List of specific metrics to process (None = all enabled)
            
        Returns:
            Path to generated dashboard
        """
        try:
            self.logger.info("=" * 60)
            self.logger.info("STARTING DASHBOARD GENERATION")
            self.logger.info("=" * 60)
            
            # Initialize
            if not self.initialize():
                self.logger.error("Initialization failed")
                return None
            
            # Load queries
            queries_config = self.load_queries_config()
            if not queries_config:
                self.logger.error("No queries loaded")
                return None
            
            # Determine which metrics to process
            if metric_keys is None:
                # Use all enabled metrics from config
                metric_keys = [k for k, q in queries_config.items() if q.get("enabled", False)]
            
            self.logger.info(f"Processing {len(metric_keys)} metrics")
            
            # Process each metric
            for metric_key in metric_keys:
                # Get query config
                if metric_key not in queries_config:
                    self.logger.warning(f"Query not found in config: {metric_key}")
                    continue
                
                query_info = queries_config[metric_key]
                
                # Get metric config
                if metric_key not in METRICS:
                    self.logger.warning(f"Metric config not found: {metric_key}")
                    continue
                
                metric_config = METRICS[metric_key]
                
                # Process metric
                success, graph_html, anomaly_info = self.process_metric(
                    metric_key,
                    metric_config,
                    query_info["query"]
                )
                
                # Add to dashboard if successful
                if success and graph_html:
                    self.html_builder.add_graph(
                        graph_html,
                        metric_config.get("name", metric_key),
                        anomaly_info
                    )
            
            # Save dashboard
            dashboard_path = self.output_dir / "dashboard.html"
            self.html_builder.save_html(str(dashboard_path))
            
            # Log statistics
            self.logger.info("=" * 60)
            self.logger.info("DASHBOARD GENERATION COMPLETE")
            self.logger.info(f"Queries executed: {self.stats['queries_executed']}")
            self.logger.info(f"Graphs generated: {self.stats['graphs_generated']}")
            self.logger.info(f"Anomalies detected: {self.stats['anomalies_detected']}")
            self.logger.info(f"Errors: {self.stats['errors']}")
            self.logger.info(f"Dashboard saved to: {dashboard_path}")
            self.logger.info("=" * 60)
            
            # Close database connection
            if self.db_connection:
                self.db_connection.close()
            
            return str(dashboard_path)
        
        except Exception as e:
            self.logger.error(f"Error in dashboard run: {e}")
            self.stats["errors"] += 1
            return None

    def _notify(self, metric_key, metric_config, alerts):
        """Write simple notifications to `outputs/notifications.txt` when deviation alerts occur."""
        try:
            notif_path = self.output_dir / "notifications.txt"
            notif_path.parent.mkdir(parents=True, exist_ok=True)
            with open(notif_path, 'a', encoding='utf-8') as f:
                for a in alerts:
                    line = (f"[{datetime.now().isoformat()}] ALERT: {metric_key} - "
                            f"value={a['value']} avg={a['avg']} pct={a['pct']}%\n")
                    f.write(line)
            self.logger.info(f"Wrote {len(alerts)} notification(s) for {metric_key} to {notif_path}")
        except Exception as e:
            self.logger.error(f"Failed to write notification: {e}")


def main():
    """Main entry point."""
    try:
        orchestrator = DashboardOrchestrator()
        dashboard_path = orchestrator.run()
        
        if dashboard_path:
            print(f"\n✓ Dashboard generated successfully!")
            print(f"📊 Open in browser: {dashboard_path}")
            return 0
        else:
            print("\n✗ Dashboard generation failed. Check logs for details.")
            return 1
    
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
