# Roadmap & Future Iterations

## Current State: Iteration 1 ✓ COMPLETE

### Completed Features
- ✓ Database connection handler (SQLite, MySQL, PostgreSQL support)
- ✓ Query executor with CSV staging
- ✓ Anomaly detection (Z-score & IQR methods)
- ✓ Interactive Plotly visualizations
- ✓ Dynamic HTML dashboard generation
- ✓ 11 example SQL queries configured
- ✓ Comprehensive error handling & logging
- ✓ Configuration-driven architecture
- ✓ Cross-platform setup scripts

### Current Capabilities
- Execute multiple SQL queries simultaneously
- Save results to CSV for inspection
- Detect statistical anomalies with configurable thresholds
- Generate interactive line and bar charts
- Highlight anomalies on graphs
- Assemble all graphs into a single dashboard
- Support for different databases without code changes
- Detailed logging for debugging

---

## Iteration 2: Advanced Metrics (Planned)

### Objectives
Add support for metric-specific logic, retrospective data, and calculated metrics.

### Features to Implement

#### 2.1 Retrospective Data Ranges
```python
# Each metric can define its own lookback period
"monthly_revenue": {
    ...
    "retrospective": {
        "lookback_days": 90,        # Only last 90 days
        "comparison_period": "year"  # Compare to previous year
    }
}
```

#### 2.2 Calculated Metrics
```python
# Define metrics based on query results
"revenue_growth": {
    "type": "calculated",
    "source_metric": "monthly_revenue",
    "calculation": "growth_percent",  # % change month-over-month
    "visualization": "line"
}
```

#### 2.3 Metric-Specific Thresholds
```python
# Different thresholds per metric
"monthly_revenue": {
    "anomaly_detection": {
        "method": "zscore",
        "threshold": 2.5  # Stricter for revenue
    }
},
"genre_popularity": {
    "anomaly_detection": {
        "method": "iqr",
        "multiplier": 2.0  # Different method for categorical
    }
}
```

#### 2.4 Data Aggregation Options
```python
# Group data differently
"daily_sales": {
    "aggregation": {
        "level": "daily",
        "rollup": "weekly",  # Show as weekly in graph
        "function": "sum"    # or "avg", "max", "min"
    }
}
```

### Implementation Plan
1. Create `src/metric_processor.py` for calculated metrics
2. Add time-series filtering to `query_executor.py`
3. Extend `metrics_config.py` with new configuration options
4. Update documentation with examples

### Timeline
- **2-3 weeks development**
- **1 week testing & documentation**

---

## Iteration 3: Notification System (Planned)

### Objectives
Alert users immediately when anomalies are detected via email, Slack, or other channels.

### Features to Implement

#### 3.1 Email Notifications
```python
# config/notification_config.py
NOTIFICATIONS = {
    "email": {
        "enabled": True,
        "smtp_server": "smtp.gmail.com",
        "smtp_port": 587,
        "sender_email": "alerts@company.com",
        "recipients": ["admin@company.com"],
        "alert_on_anomaly": True,
        "daily_summary": True
    }
}
```

#### 3.2 Slack Integration
```python
NOTIFICATIONS = {
    "slack": {
        "enabled": True,
        "webhook_url": "https://hooks.slack.com/...",
        "channel": "#alerts",
        "mention_users": ["@admin"],
        "threshold_alerts": True
    }
}
```

#### 3.3 Notification Manager
```python
# src/notification_manager.py
class NotificationManager:
    def send_anomaly_alert(self, metric, anomalies)
    def send_daily_summary(self, summary)
    def send_threshold_warning(self, metric, value, threshold)
```

#### 3.4 Alert Rules
```python
"monthly_revenue": {
    "alerts": {
        "on_anomaly": True,
        "email_recipients": ["finance@company.com"],
        "slack_channel": "#revenue-alerts",
        "custom_message": "Revenue anomaly detected!"
    }
}
```

### Implementation Plan
1. Create `src/notification_manager.py`
2. Add email handler (using smtplib)
3. Add Slack handler (using requests)
4. Extend `main.py` to send notifications
5. Create notification templates
6. Add config to `config/notification_config.py`

### Timeline
- **3-4 weeks development**
- **1 week integration & testing**

---

## Iteration 4: Real-Time Monitoring (Planned)

### Objectives
Enable scheduled execution and real-time dashboard updates.

### Features to Implement

#### 4.1 Scheduled Execution
```python
# Run dashboard generation on a schedule
SCHEDULER = {
    "enabled": True,
    "frequency": "hourly",      # or "daily", "weekly"
    "time": "09:00",            # Time to run
    "timezone": "UTC"
}
```

#### 4.2 Dashboard Auto-Refresh
```html
<!-- outputs/dashboard.html -->
<!-- Auto-refresh every 30 minutes -->
<meta http-equiv="refresh" content="1800">
```

#### 4.3 Data Caching
```python
# Avoid re-executing queries within time window
CACHING = {
    "enabled": True,
    "ttl_minutes": 30,      # Cache valid for 30 min
    "storage": "csv"        # Use CSV cache
}
```

#### 4.4 Change Detection
```python
# Track what changed since last run
class ChangeDetector:
    def compare_runs(self, current, previous)
    def highlight_changes(self, metrics)
    def calculate_deltas(self, data)
```

### Implementation Plan
1. Add APScheduler integration
2. Implement caching layer
3. Create change detection logic
4. Add delta visualization to graphs
5. Store historical snapshots

### Timeline
- **4 weeks development**
- **2 weeks testing**

---

## Iteration 5: Advanced Analytics & UI (Planned)

### Objectives
Add drill-down capabilities, filtering, and advanced analytics.

### Features to Implement

#### 5.1 Web Dashboard (Flask/Django)
```python
# Replace static HTML with interactive web interface
from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def dashboard():
    metrics = load_all_metrics()
    return render_template('dashboard.html', metrics=metrics)
```

#### 5.2 Filtering & Drill-Down
```html
<!-- Filter by date range -->
<input type="date" id="start_date">
<input type="date" id="end_date">
<button onclick="updateDashboard()">Apply Filters</button>

<!-- Click to drill down -->
<div onclick="drillDown('monthly_revenue')">
    View Daily Breakdown
</div>
```

#### 5.3 Predictive Analytics
```python
# Forecast future values
class Forecaster:
    def predict_trend(self, historical_data, periods=30)
    def confidence_interval(self, predictions)
    def detect_seasonality(self, time_series)
```

#### 5.4 Correlation Analysis
```python
# Find relationships between metrics
class CorrelationAnalyzer:
    def find_correlated_metrics(self, metric1, metric2)
    def generate_correlation_matrix(self)
```

### Implementation Plan
1. Set up Flask/Django project structure
2. Create interactive HTML templates
3. Add client-side filtering with JavaScript
4. Implement forecasting with statsmodels
5. Build correlation visualization

### Timeline
- **6-8 weeks development**
- **3 weeks testing & UI refinement**

---

## Iteration 6: Enterprise Features (Planned)

### Objectives
Add authentication, audit trails, and compliance features.

### Features to Implement

#### 6.1 User Authentication
```python
# Role-based access control
AUTH = {
    "enabled": True,
    "type": "ldap",  # or "oauth", "local"
    "roles": {
        "viewer": ["view_dashboard"],
        "editor": ["view_dashboard", "edit_metrics"],
        "admin": ["all"]
    }
}
```

#### 6.2 Audit Logging
```python
# Track all actions
class AuditLogger:
    def log_action(self, user, action, resource)
    def log_anomaly_alert(self, metric, anomaly, timestamp)
```

#### 6.3 Data Retention
```python
# Archive old data
RETENTION = {
    "dashboard_history": "90 days",
    "anomaly_logs": "1 year",
    "csv_files": "30 days"
}
```

#### 6.4 Export Capabilities
```python
# Multiple export formats
class Exporter:
    def export_pdf(self, dashboard)
    def export_excel(self, metrics_data)
    def export_json(self, dashboard_config)
```

### Timeline
- **8-10 weeks development**
- **4 weeks testing & documentation**

---

## Implementation Priorities

### Phase 1 (Current)
- [x] Core pipeline (Query → Anomaly Detection → Visualization)
- [x] Configuration-driven architecture
- [x] Error handling & logging

### Phase 2 (Next - Iteration 2)
- [ ] Retrospective data ranges
- [ ] Calculated metrics
- [ ] Advanced aggregations

### Phase 3 (Iteration 3)
- [ ] Email notifications
- [ ] Slack integration
- [ ] Custom alert rules

### Phase 4 (Iteration 4)
- [ ] Scheduled execution
- [ ] Real-time updates
- [ ] Change detection

### Phase 5 (Iteration 5)
- [ ] Web interface
- [ ] Predictive analytics
- [ ] Drill-down analysis

### Phase 6 (Iteration 6)
- [ ] Authentication
- [ ] Audit trails
- [ ] Enterprise compliance

---

## Development Guidelines

### Code Quality Standards
- All code must have docstrings
- Type hints where applicable
- Unit tests for new features
- PEP 8 compliance

### Testing Strategy
- Unit tests for business logic
- Integration tests for pipeline
- Manual testing of visualizations
- Load testing for performance

### Documentation
- Update README for each iteration
- Add code examples
- Create migration guides
- Maintain changelog

### Performance Targets
- Dashboard generation: < 30 seconds (< 20 queries)
- Query execution: < 5 seconds per query
- Browser rendering: < 2 seconds
- Anomaly detection: < 1 second per metric

---

## Technical Debt & Cleanup

### Current (Iteration 1)
- [ ] Add unit tests
- [ ] Performance profiling
- [ ] Code review checklist
- [ ] Database connection pooling

### Future Iterations
- [ ] Refactor HTML builder (use templating engine)
- [ ] Move to async query execution
- [ ] Implement query optimization
- [ ] Add query result caching

---

## Version History

| Version | Release | Status | Features |
|---------|---------|--------|----------|
| 1.0 | Nov 2024 | ✓ Complete | Core pipeline, anomaly detection, visualization |
| 2.0 | Jan 2025 | Planned | Calculated metrics, retrospective data, advanced aggregations |
| 3.0 | Mar 2025 | Planned | Notifications (Email/Slack), alert rules |
| 4.0 | May 2025 | Planned | Scheduled execution, real-time updates, caching |
| 5.0 | Jul 2025 | Planned | Web UI, filtering, predictive analytics |
| 6.0 | Sep 2025 | Planned | Authentication, audit trails, enterprise features |

---

## How to Contribute to Next Iterations

1. **Fork/Clone** the repository
2. **Create feature branch**: `git checkout -b feature/iteration-2-calculated-metrics`
3. **Follow code style**: PEP 8, type hints, docstrings
4. **Write tests**: Unit and integration tests required
5. **Update docs**: README, docstrings, examples
6. **Submit PR**: Include description of changes

---

## Questions & Support

For implementation details, best practices, or suggestions:
- Check existing code documentation
- Review README.md and GETTING_STARTED.md
- Examine config examples
- Test with sample Chinook.db database

---

**Last Updated**: November 2024
**Current Iteration**: 1 (Complete)
**Next Iteration**: 2 (Planned for Jan 2025)
