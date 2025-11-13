# Data Monitoring Dashboard

A modular, scalable system for monitoring database metrics with anomaly detection and interactive visualizations.

## Features

- **Multi-Query Support**: Execute multiple SQL queries simultaneously
- **Anomaly Detection**: Statistical detection using Z-score or IQR methods
- **Interactive Visualizations**: Plotly-based charts with hover information
- **Modular Architecture**: Easy to extend with new metrics
- **Error Handling**: Graceful error handling - one failure doesn't stop the pipeline
- **Configuration-Driven**: Define metrics and queries in JSON files
- **CSV Staging**: Query results saved for inspection and reuse
- **Comprehensive Logging**: Track execution and debug issues

## Project Structure

```
ProjectA/
├── config/
│   ├── database_config.py       # Database connection settings
│   ├── metrics_config.py        # Metric definitions and thresholds
│   └── logging_config.py        # Logging configuration
├── src/
│   ├── database_connection.py   # Database connection handler
│   ├── query_executor.py        # Execute queries and save results
│   ├── anomaly_detector.py      # Statistical anomaly detection
│   ├── graph_generator.py       # Create Plotly visualizations
│   └── html_builder.py          # Aggregate into dashboard
├── queries/
│   └── metrics_queries.json     # SQL queries configuration
├── outputs/
│   ├── csv/                     # Query results (CSV files)
│   ├── graphs/                  # Individual graph HTML files
│   └── dashboard.html           # Final dashboard
├── main.py                      # Main orchestration script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## Requirements

- Python 3.7+
- SQLite3 (included with Python) or other database with appropriate drivers
- Libraries: pandas, plotly

## Installation

1. **Clone/Download the project**:
   ```bash
   cd ProjectA
   ```

2. **Create a virtual environment (recommended)**:
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Place your database file**:
   - For SQLite: Place `Chinook.db` in the ProjectA root directory
   - For other databases: Update `config/database_config.py` with credentials

## Quick Start

### Run the Dashboard Generator

```bash
python main.py
```

This will:
1. Load database configuration
2. Execute all enabled queries
3. Save results to CSV files
4. Detect anomalies
5. Generate interactive graphs
6. Create a combined dashboard HTML
7. Save to `outputs/dashboard.html`

### View the Dashboard

Open `outputs/dashboard.html` in your web browser.

## Configuration Guide

### 1. Database Configuration (`config/database_config.py`)

Change `DB_TYPE` and set connection parameters:

```python
DB_TYPE = "sqlite"  # or "mysql", "postgresql"
DB_PATH = "path/to/Chinook.db"
```

### 2. Define Metrics (`config/metrics_config.py`)

Add new metrics with visualization and anomaly detection settings:

```python
"new_metric": {
    "name": "Metric Display Name",
    "query_name": "new_metric",
    "chart_type": "line",  # or "bar"
    "x_axis": "column_name",
    "y_axis": "value_column",
    "anomaly_detection": {
        "enabled": True,
        "method": "zscore",  # or "iqr"
        "threshold": 2.0,
        "min_data_points": 3
    },
    "visualization": {
        "title": "Display Title",
        "x_label": "X Axis",
        "y_label": "Y Axis",
        "height": 500,
        "width": 1000
    }
}
```

### 3. Add Queries (`queries/metrics_queries.json`)

Define SQL queries:

```json
{
  "new_metric": {
    "name": "Metric Name",
    "query": "SELECT ... FROM ...",
    "enabled": true
  }
}
```

## Anomaly Detection Methods

### Z-Score Method
- Detects values that deviate significantly from the mean
- Formula: `Z = (X - mean) / std_dev`
- Threshold: 2.0 = 2 standard deviations (95% confidence)
- Best for: Normal distributions

### IQR Method
- Uses quartiles to detect outliers
- Finds values outside [Q1 - 1.5×IQR, Q3 + 1.5×IQR]
- Multiplier: 1.5 for standard, 3.0 for extreme outliers
- Best for: Skewed distributions

## Output Files

- **CSV Files** (`outputs/csv/`): Raw query results for inspection
- **Individual Graphs** (`outputs/graphs/`): Standalone HTML files per metric
- **Dashboard** (`outputs/dashboard.html`): Combined dashboard with all metrics

## Logging

Logs are saved to `logs/dashboard.log` with timestamps. Check this file for detailed execution information.

## Extending the Dashboard

### Add a New Metric

1. Add to `config/metrics_config.py`:
   ```python
   "new_metric": { ... }
   ```

2. Add to `queries/metrics_queries.json`:
   ```json
   "new_metric": { "query": "...", "enabled": true }
   ```

3. Run `python main.py`

### Add More Queries

Simply add more entries to `queries/metrics_queries.json` and `config/metrics_config.py`.

## Future Iterations

- **Iteration 2**: Add retrospective data ranges, calculated metrics
- **Iteration 3**: Implement notification system (Email, Slack, etc.)
- **Iteration 4**: Add real-time updates, caching, performance optimization
- **Iteration 5**: Web interface with filtering and drill-down capabilities

## Troubleshooting

### Database Connection Error
- Ensure database file exists at the path specified
- For non-SQLite databases, verify credentials in `config/database_config.py`

### No Data in Results
- Check SQL syntax in `queries/metrics_queries.json`
- Ensure table and column names are correct
- Run query directly in database client to verify

### Graph Not Appearing
- Check logs for Plotly errors
- Ensure numeric columns are recognized as numbers
- Verify column names in metric configuration match query results

### Check Logs
```bash
# View real-time logs
tail -f logs/dashboard.log

# Search for errors
grep ERROR logs/dashboard.log
```

## Performance Tips

1. **Index your database**: Especially on join columns and GROUP BY fields
2. **Limit data**: Use WHERE clauses or LIMIT for large datasets
3. **Batch processing**: Process multiple dashboards in sequence
4. **Cache results**: CSV files persist for inspection without re-querying

## Support for Different Databases

### SQLite (Default)
- No setup needed
- Single file database
- Perfect for demos and development

### MySQL
```python
DB_TYPE = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "password"
DB_NAME = "database_name"
# pip install mysql-connector-python
```

### PostgreSQL
```python
DB_TYPE = "postgresql"
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_NAME = "database_name"
# pip install psycopg2-binary
```

## License

This project is provided as-is for educational and commercial use.

## Contact

For issues, improvements, or feature requests, please refer to the project documentation.
