# Quick Reference Card

## Setup & Run

### Windows
```bash
setup.bat      # First time: setup environment
run.bat        # Every time: run dashboard generator
```

### macOS/Linux
```bash
bash setup.sh  # First time: setup environment
bash run.sh    # Every time: run dashboard generator
```

### Manual (Any OS)
```bash
python -m venv venv
source venv/bin/activate      # Linux/macOS
venv\Scripts\activate          # Windows
pip install -r requirements.txt
python main.py
```

---

## File Locations

| File | Location | Purpose |
|------|----------|---------|
| Database config | `config/database_config.py` | Set DB type & credentials |
| Metrics config | `config/metrics_config.py` | Define metrics & thresholds |
| Queries | `queries/metrics_queries.json` | SQL queries |
| Dashboard | `outputs/dashboard.html` | **View this in browser** |
| Logs | `logs/dashboard.log` | Debug info |
| CSV data | `outputs/csv/` | Query results |

---

## Customization

### Add New Metric (2 steps)

**Step 1**: Add to `config/metrics_config.py`
```python
"new_metric": {
    "name": "Display Name",
    "query_name": "new_metric",
    "chart_type": "line",  # or "bar"
    "x_axis": "column1",
    "y_axis": "column2",
    "anomaly_detection": {
        "enabled": True,
        "method": "zscore",
        "threshold": 2.0,
        "min_data_points": 3
    },
    "visualization": {
        "title": "Title",
        "x_label": "X",
        "y_label": "Y",
        "height": 500,
        "width": 1000
    }
}
```

**Step 2**: Add to `queries/metrics_queries.json`
```json
{
  "new_metric": {
    "name": "Display Name",
    "query": "SELECT column1, column2 FROM table GROUP BY column1",
    "enabled": true
  }
}
```

**Run**: `python main.py`

---

## Database Configuration

### SQLite (Default)
```python
DB_TYPE = "sqlite"
DB_PATH = "Chinook.db"
```

### MySQL
```python
DB_TYPE = "mysql"
DB_HOST = "localhost"
DB_PORT = 3306
DB_USER = "root"
DB_PASSWORD = "password"
DB_NAME = "database"
# pip install mysql-connector-python
```

### PostgreSQL
```python
DB_TYPE = "postgresql"
DB_HOST = "localhost"
DB_PORT = 5432
DB_USER = "postgres"
DB_PASSWORD = "password"
DB_NAME = "database"
# pip install psycopg2-binary
```

---

## Anomaly Detection Methods

### Z-Score (Normal Distribution)
```python
"anomaly_detection": {
    "method": "zscore",
    "threshold": 2.0        # 2 = 95% confidence
}
```
- Threshold 1.0 = 68%
- Threshold 2.0 = 95% (default)
- Threshold 3.0 = 99.7%

### IQR (Any Distribution)
```python
"anomaly_detection": {
    "method": "iqr",
    "multiplier": 1.5       # 1.5 = normal, 3.0 = extreme
}
```

---

## Chart Types

### Line Chart
```python
"chart_type": "line"
# Best for: Time series, trends
```

### Bar Chart
```python
"chart_type": "bar"
# Best for: Categories, comparisons
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "Database not found" | Put `Chinook.db` in project root |
| "No results" | Check SQL syntax in metrics_queries.json |
| "No anomalies detected" | Lower threshold in metrics_config.py |
| "Empty dashboard" | Check logs/dashboard.log for errors |
| "Module not found" | Run `pip install -r requirements.txt` |

---

## Viewing Results

### Open Dashboard
```bash
# Windows
start outputs/dashboard.html

# macOS
open outputs/dashboard.html

# Linux
xdg-open outputs/dashboard.html

# Or drag file to browser
```

### Check Logs
```bash
tail -f logs/dashboard.log          # Real-time
tail -20 logs/dashboard.log         # Last 20 lines
grep ERROR logs/dashboard.log       # Show errors only
```

### Inspect Query Results
```bash
# Open CSV files in Excel or text editor
outputs/csv/metric_name.csv
```

---

## Pipeline Flow

```
1. Load database config → Connect to DB
2. Load query config → Execute SQL queries → Save CSV
3. Load data → Detect anomalies → Mark abnormal points
4. Create visualizations → Generate graphs → Save HTML
5. Combine all graphs → Create dashboard.html
6. ✓ Done! Open in browser
```

---

## Output Files

### Dashboard
- **File**: `outputs/dashboard.html`
- **Open in**: Web browser
- **Contains**: All graphs, anomaly summary, styling

### CSV Data
- **Location**: `outputs/csv/`
- **Use for**: Inspecting raw data, debugging

### Individual Graphs
- **Location**: `outputs/graphs/`
- **Use for**: Sharing individual charts

### Logs
- **File**: `logs/dashboard.log`
- **Use for**: Debugging errors, tracking execution

---

## Configuration Priority

1. **Environment** (actual database)
2. **Database config** (`config/database_config.py`)
3. **Queries** (`queries/metrics_queries.json`)
4. **Metrics** (`config/metrics_config.py`)
5. **Main orchestrator** (`main.py`)

Change order: Update priority from top to bottom

---

## Common Tasks

### Run Dashboard
```bash
run.bat          # Windows
bash run.sh      # macOS/Linux
```

### Add 5 New Metrics
1. Add entries to `config/metrics_config.py`
2. Add entries to `queries/metrics_queries.json`
3. Run `python main.py`

### Change Database
1. Update `config/database_config.py`
2. Install driver if needed (`pip install ...`)
3. Run `python main.py`

### Adjust Anomaly Sensitivity
1. Edit threshold in `config/metrics_config.py`
2. Lower = more sensitive, Higher = less sensitive
3. Run `python main.py`

### Enable/Disable Metrics
1. Edit `queries/metrics_queries.json`
2. Set `"enabled": true` or `"enabled": false`
3. Run `python main.py`

### Debug Issues
1. Run `python main.py`
2. Check `logs/dashboard.log`
3. Look for ERROR or WARNING messages
4. Fix the issue, run again

---

## Performance Tips

| Problem | Solution |
|---------|----------|
| Slow queries | Add LIMIT, use WHERE clause |
| Slow dashboard | Disable anomaly detection for some metrics |
| Slow database | Create indexes on join columns |
| Memory usage | Process fewer metrics at once |

---

## Directory Structure

```
ProjectA/
├── config/              ← Configurations
│   ├── database_config.py
│   ├── metrics_config.py
│   └── logging_config.py
├── src/                 ← Source code
│   ├── database_connection.py
│   ├── query_executor.py
│   ├── anomaly_detector.py
│   ├── graph_generator.py
│   └── html_builder.py
├── queries/             ← SQL queries
│   └── metrics_queries.json
├── outputs/             ← Generated files
│   ├── csv/             ← Query results
│   ├── graphs/          ← Individual graphs
│   └── dashboard.html   ← MAIN DASHBOARD
├── logs/                ← Execution logs
├── main.py              ← Entry point
├── setup.bat / setup.sh
├── run.bat / run.sh
└── requirements.txt     ← Dependencies
```

---

## Key Concepts

| Term | Meaning | Example |
|------|---------|---------|
| Metric | A value you want to monitor | Monthly Revenue |
| Query | SQL to fetch metric data | SELECT revenue FROM Invoice |
| Anomaly | Unusual data point | Revenue 10x higher than normal |
| Detection | Finding anomalies | Z-score > 2 std devs |
| Threshold | Sensitivity setting | 2.0 for 95% confidence |
| Chart | Visual representation | Line graph, bar chart |
| Dashboard | Collection of charts | HTML with all graphs |

---

## Python Version

- **Minimum**: Python 3.7
- **Recommended**: Python 3.9+
- **Check version**: `python --version`

## Required Libraries

- pandas 2.0.3
- plotly 5.17.0

Install all: `pip install -r requirements.txt`

---

## Support Files

| File | Topic |
|------|-------|
| GETTING_STARTED.md | Quick start guide |
| README.md | Full documentation |
| IMPLEMENTATION_GUIDE.md | Architecture & detailed guide |
| ROADMAP.md | Future iterations |
| This file | Quick reference |

---

## Success Checklist

- [ ] Python 3.7+ installed
- [ ] Project folder created
- [ ] `setup.bat` or `setup.sh` run successfully
- [ ] Database file placed in project root
- [ ] `run.bat` or `run.sh` executed without errors
- [ ] `outputs/dashboard.html` generated
- [ ] Dashboard opens in web browser
- [ ] Graphs and data appear correctly
- [ ] Logs show no errors (check logs/dashboard.log)

**If all checked**: ✓ System is working!

---

**Quick Reference Card v1.0** | November 2024
