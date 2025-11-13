# Getting Started with Data Monitoring Dashboard

## Overview

This project is a modular, production-ready system for building dynamic data monitoring dashboards. The first iteration includes:
- Database connection handling (SQLite, MySQL, PostgreSQL)
- Query execution and CSV staging
- Statistical anomaly detection (Z-score & IQR methods)
- Interactive Plotly visualizations
- Automated dashboard generation with anomaly highlighting

## Quick Start (5 minutes)

### Windows

1. **Download/Extract the project**

2. **Run setup**:
   ```bash
   setup.bat
   ```
   This will:
   - Create a Python virtual environment
   - Install dependencies
   - Create necessary directories
   - Check for database file

3. **Place your database**:
   - Put `Chinook.db` in the project root directory
   - Or update `config/database_config.py` with your database path

4. **Run the dashboard**:
   ```bash
   run.bat
   ```
   - Generates all graphs
   - Detects anomalies
   - Creates `outputs/dashboard.html`

5. **View results**:
   - Open `outputs/dashboard.html` in your web browser
   - Check `logs/dashboard.log` for detailed execution info

### macOS/Linux

1. **Run setup**:
   ```bash
   bash setup.sh
   ```

2. **Place your database**:
   - Put `Chinook.db` in the project root
   - Or update `config/database_config.py`

3. **Run the dashboard**:
   ```bash
   bash run.sh
   ```

4. **View results**:
   - Open `outputs/dashboard.html` in your browser

## Project Architecture

```
ProjectA/
├── config/
│   ├── database_config.py       ← Database settings
│   ├── metrics_config.py        ← Metric definitions
│   └── logging_config.py        ← Logging setup
│
├── src/
│   ├── database_connection.py   ← DB connector (SQLite/MySQL/PostgreSQL)
│   ├── query_executor.py        ← Executes queries, saves to CSV
│   ├── anomaly_detector.py      ← Z-score & IQR detection
│   ├── graph_generator.py       ← Plotly visualizations
│   └── html_builder.py          ← Combines graphs into dashboard
│
├── queries/
│   └── metrics_queries.json     ← SQL queries (11 example queries)
│
├── outputs/
│   ├── csv/                     ← Query results (CSV)
│   ├── graphs/                  ← Individual HTML graphs
│   └── dashboard.html           ← Main dashboard
│
├── main.py                      ← Orchestration (runs entire pipeline)
├── setup.bat / setup.sh         ← Environment setup
├── run.bat / run.sh             ← Run the dashboard
├── requirements.txt             ← Python dependencies
└── README.md                    ← Full documentation
```

## How It Works

### Pipeline Flow

```
1. DATABASE CONNECTION
   └─→ config/database_config.py → database_connection.py

2. QUERY EXECUTION
   └─→ queries/metrics_queries.json → query_executor.py → outputs/csv/

3. ANOMALY DETECTION
   └─→ anomaly_detector.py (Z-score or IQR method)

4. GRAPH GENERATION
   └─→ config/metrics_config.py → graph_generator.py → Plotly figures

5. DASHBOARD ASSEMBLY
   └─→ html_builder.py → outputs/dashboard.html
```

## Configuration

### 1. Database Configuration

**File**: `config/database_config.py`

**SQLite (default)**:
```python
DB_TYPE = "sqlite"
DB_PATH = "Chinook.db"  # Place file in project root
```

**MySQL**:
```python
DB_TYPE = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "your_password"
DB_NAME = "your_database"
# pip install mysql-connector-python
```

**PostgreSQL**:
```python
DB_TYPE = "postgresql"
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "postgres"
DB_PASSWORD = "your_password"
DB_NAME = "your_database"
# pip install psycopg2-binary
```

### 2. Define Metrics

**File**: `config/metrics_config.py`

Example:
```python
"monthly_revenue": {
    "name": "Monthly Revenue Trend",
    "query_name": "monthly_revenue",
    "chart_type": "line",           # or "bar"
    "x_axis": "month",              # Column from query
    "y_axis": "revenue",            # Column from query
    "anomaly_detection": {
        "enabled": True,
        "method": "zscore",         # or "iqr"
        "threshold": 2.0,           # Z-score: 2 = 2 std devs
        "min_data_points": 3
    },
    "visualization": {
        "title": "Monthly Revenue",
        "x_label": "Month",
        "y_label": "Revenue ($)",
        "height": 500,
        "width": 1000,
        "template": "plotly_white"
    }
}
```

### 3. Add SQL Queries

**File**: `queries/metrics_queries.json`

Example:
```json
{
  "monthly_revenue": {
    "name": "Monthly Revenue Trend",
    "query": "SELECT strftime('%Y-%m', InvoiceDate) AS month, SUM(Total) AS revenue FROM Invoice GROUP BY month ORDER BY month;",
    "enabled": true
  },
  "sales_by_country": {
    "name": "Sales by Country",
    "query": "SELECT BillingCountry AS country, SUM(Total) AS total_sales FROM Invoice GROUP BY BillingCountry ORDER BY total_sales DESC;",
    "enabled": true
  }
}
```

## Understanding Anomaly Detection

### Z-Score Method
- **Best for**: Normally distributed data
- **How it works**: Measures how many standard deviations from the mean
- **Formula**: `Z = (X - mean) / std_dev`
- **Thresholds**:
  - 1.0 = 68% confidence level
  - 2.0 = 95% confidence level (default)
  - 3.0 = 99.7% confidence level

**Example**:
```python
"anomaly_detection": {
    "method": "zscore",
    "threshold": 2.0,           # Detect values > 2 std devs away
    "min_data_points": 3
}
```

### IQR Method (Interquartile Range)
- **Best for**: Skewed or non-normal data
- **How it works**: Uses quartiles to define normal range
- **Formula**: Outliers = values outside [Q1 - 1.5×IQR, Q3 + 1.5×IQR]
- **Multipliers**:
  - 1.5 = standard outliers (default)
  - 3.0 = extreme outliers only

**Example**:
```python
"anomaly_detection": {
    "method": "iqr",
    "multiplier": 1.5,          # 1.5 for normal, 3.0 for extreme
    "min_data_points": 3
}
```

## Extending the Dashboard

### Add a New Metric (Step-by-Step)

**Step 1**: Add to `config/metrics_config.py`:
```python
METRICS = {
    # ... existing metrics ...
    "new_metric_name": {
        "name": "Display Name",
        "query_name": "new_metric_name",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "value",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 2.0,
            "min_data_points": 3
        },
        "visualization": {
            "title": "New Metric Title",
            "x_label": "X Axis",
            "y_label": "Y Axis",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    }
}
```

**Step 2**: Add to `queries/metrics_queries.json`:
```json
{
  "new_metric_name": {
    "name": "Display Name",
    "query": "SELECT ... FROM ... GROUP BY ...",
    "enabled": true
  }
}
```

**Step 3**: Run:
```bash
python main.py
```

## Viewing Output Files

### Dashboard
- **File**: `outputs/dashboard.html`
- **Contents**: All graphs, anomaly summary, interactive visualizations
- **Open in**: Any web browser

### Individual Graphs
- **Location**: `outputs/graphs/`
- **Format**: Standalone HTML files (can be shared separately)
- **Usage**: Embed in other applications if needed

### Query Results
- **Location**: `outputs/csv/`
- **Format**: CSV files (one per metric)
- **Use for**: 
  - Data inspection without running queries again
  - Debugging anomaly detection
  - Sharing raw data

### Logs
- **File**: `logs/dashboard.log`
- **Contents**: Execution timeline, errors, warnings
- **Check when**: Something doesn't work as expected

## Troubleshooting

### "Database file not found"
- **Issue**: Can't find `Chinook.db`
- **Solution**: 
  1. Verify file is in project root directory
  2. Check `config/database_config.py` has correct path
  3. Ensure file extension is `.db`

### "Query returns no results"
- **Issue**: Graphs are empty
- **Solution**:
  1. Test the SQL query directly in your database
  2. Check table and column names are correct
  3. Verify the query runs without errors

### "ImportError: No module named..."
- **Issue**: Missing Python package
- **Solution**: 
  ```bash
  pip install -r requirements.txt
  ```

### "No anomalies detected but expecting some"
- **Issue**: Threshold too high
- **Solution**:
  1. Lower the `threshold` in metric config
  2. Check data range (e.g., 2.0 might be too strict for small datasets)
  3. Verify data actually has outliers

### "Dashboard won't open in browser"
- **Issue**: HTML file won't load
- **Solution**:
  1. Check `outputs/dashboard.html` exists
  2. Try dragging file to browser
  3. Or use: `python -m http.server` and open `localhost:8000`

## Performance Considerations

1. **Large Datasets**: Add LIMIT to queries
   ```sql
   SELECT ... FROM ... LIMIT 1000
   ```

2. **Slow Queries**: Use database indexes
   ```sql
   CREATE INDEX idx_date ON Invoice(InvoiceDate);
   ```

3. **Multiple Metrics**: Process in parallel (future iteration)

4. **Browser Performance**: 
   - Limit to ~20 graphs per dashboard
   - Use aggregated/summarized data
   - Consider pagination for many metrics

## Next Steps

1. **Try it out**: Run `python main.py` with sample data
2. **Add your metrics**: Modify config files for your data
3. **Schedule it**: Set up Windows Task Scheduler or cron job to run daily
4. **Extend it**: Use Iteration 2-3 features (notifications, more metrics)
5. **Deploy**: Move to production server with your database

## File Locations Reference

| Purpose | File |
|---------|------|
| Database settings | `config/database_config.py` |
| Metric definitions | `config/metrics_config.py` |
| Logging setup | `config/logging_config.py` |
| SQL queries | `queries/metrics_queries.json` |
| Generated dashboard | `outputs/dashboard.html` |
| CSV data | `outputs/csv/` |
| Individual graphs | `outputs/graphs/` |
| Execution logs | `logs/dashboard.log` |

## Support & Documentation

- **Full README**: See `README.md` for comprehensive documentation
- **Code Comments**: Each module has detailed docstrings
- **Logs**: Check `logs/dashboard.log` for execution details
- **Examples**: Sample queries provided in `queries/metrics_queries.json`

---

**You're all set!** Start with `setup.bat` (Windows) or `setup.sh` (macOS/Linux), then run your dashboard generator.
