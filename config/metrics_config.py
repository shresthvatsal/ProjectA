"""
Metrics configuration module.
Defines all metrics, queries, thresholds, and visualization settings.
"""

METRICS = {
    "monthly_revenue": {
        "name": "Monthly Revenue Trend",
        "query_name": "monthly_revenue",
        "chart_type": "line",
        "x_axis": "month",
        "y_axis": "revenue",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",  # "zscore" or "iqr"
            "threshold": 2.0,  # Z-score threshold (2.0 = 2 std devs)
            "min_data_points": 3
        },
        "visualization": {
            "title": "Monthly Revenue Trend",
            "x_label": "Month",
            "y_label": "Revenue ($)",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    },
    "sales_by_country": {
        "name": "Sales by Country",
        "query_name": "sales_by_country",
        "chart_type": "bar",
        "x_axis": "country",
        "y_axis": "total_sales",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 2.5,
            "min_data_points": 5
        },
        "visualization": {
            "title": "Sales by Country",
            "x_label": "Country",
            "y_label": "Total Sales ($)",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    },
    "genre_popularity": {
        "name": "Genre Popularity",
        "query_name": "genre_popularity",
        "chart_type": "bar",
        "x_axis": "genre",
        "y_axis": "track_count",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 2.0,
            "min_data_points": 3
        },
        "visualization": {
            "title": "Genre Popularity",
            "x_label": "Genre",
            "y_label": "Track Count",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    },
    "employee_sales": {
        "name": "Employee Sales Performance",
        "query_name": "employee_sales_performance",
        "chart_type": "bar",
        "x_axis": "employee",
        "y_axis": "total_sales",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 2.0,
            "min_data_points": 3
        },
        "visualization": {
            "title": "Employee Sales Performance",
            "x_label": "Employee",
            "y_label": "Total Sales ($)",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    },
    "revenue_by_year": {
        "name": "Revenue by Year",
        "query_name": "revenue_by_year",
        "chart_type": "line",
        "x_axis": "year",
        "y_axis": "revenue",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 2.0,
            "min_data_points": 3
        },
        "visualization": {
            "title": "Revenue by Year",
            "x_label": "Year",
            "y_label": "Revenue ($)",
            "height": 500,
            "width": 1000,
            "template": "plotly_white"
        }
    }
    ,
    # 34 daily data sources - line charts with daily_count and avg_load
    
    "daily_source_01": {
        "name": "Daily Source 01",
        "query_name": "daily_source_01",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {
            "enabled": True,
            "method": "zscore",
            "threshold": 3.0,
            "min_data_points": 10
        },
        "deviation_alert_pct": 50,
        "visualization": {
            "title": "Daily Source 01",
            "x_label": "Date",
            "y_label": "Daily Count",
            "height": 480,
            "width": 900,
            "template": "plotly_white"
        }
    },
    "daily_source_02": {
        "name": "Daily Source 02",
        "query_name": "daily_source_02",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 02", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_03": {
        "name": "Daily Source 03",
        "query_name": "daily_source_03",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 03", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_04": {
        "name": "Daily Source 04",
        "query_name": "daily_source_04",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 04", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_05": {
        "name": "Daily Source 05",
        "query_name": "daily_source_05",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 05", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_06": {
        "name": "Daily Source 06",
        "query_name": "daily_source_06",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 06", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_07": {
        "name": "Daily Source 07",
        "query_name": "daily_source_07",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 07", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_08": {
        "name": "Daily Source 08",
        "query_name": "daily_source_08",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 08", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_09": {
        "name": "Daily Source 09",
        "query_name": "daily_source_09",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 09", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_10": {
        "name": "Daily Source 10",
        "query_name": "daily_source_10",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 10", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_11": {
        "name": "Daily Source 11",
        "query_name": "daily_source_11",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 11", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_12": {
        "name": "Daily Source 12",
        "query_name": "daily_source_12",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 12", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_13": {
        "name": "Daily Source 13",
        "query_name": "daily_source_13",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 13", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_14": {
        "name": "Daily Source 14",
        "query_name": "daily_source_14",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 14", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_15": {
        "name": "Daily Source 15",
        "query_name": "daily_source_15",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 15", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_16": {
        "name": "Daily Source 16",
        "query_name": "daily_source_16",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 16", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_17": {
        "name": "Daily Source 17",
        "query_name": "daily_source_17",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 17", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_18": {
        "name": "Daily Source 18",
        "query_name": "daily_source_18",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 18", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_19": {
        "name": "Daily Source 19",
        "query_name": "daily_source_19",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 19", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_20": {
        "name": "Daily Source 20",
        "query_name": "daily_source_20",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 20", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_21": {
        "name": "Daily Source 21",
        "query_name": "daily_source_21",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 21", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_22": {
        "name": "Daily Source 22",
        "query_name": "daily_source_22",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 22", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_23": {
        "name": "Daily Source 23",
        "query_name": "daily_source_23",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 23", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_24": {
        "name": "Daily Source 24",
        "query_name": "daily_source_24",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 24", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_25": {
        "name": "Daily Source 25",
        "query_name": "daily_source_25",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 25", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_26": {
        "name": "Daily Source 26",
        "query_name": "daily_source_26",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 26", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_27": {
        "name": "Daily Source 27",
        "query_name": "daily_source_27",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 27", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_28": {
        "name": "Daily Source 28",
        "query_name": "daily_source_28",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 28", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_29": {
        "name": "Daily Source 29",
        "query_name": "daily_source_29",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 29", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_30": {
        "name": "Daily Source 30",
        "query_name": "daily_source_30",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 30", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_31": {
        "name": "Daily Source 31",
        "query_name": "daily_source_31",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 31", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_32": {
        "name": "Daily Source 32",
        "query_name": "daily_source_32",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 32", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_33": {
        "name": "Daily Source 33",
        "query_name": "daily_source_33",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 33", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    },
    "daily_source_34": {
        "name": "Daily Source 34",
        "query_name": "daily_source_34",
        "chart_type": "line",
        "x_axis": "date",
        "y_axis": "daily_count",
        "anomaly_detection": {"enabled": True, "method": "zscore", "threshold": 3.0, "min_data_points": 10},
        "deviation_alert_pct": 50,
        "visualization": {"title": "Daily Source 34", "x_label": "Date", "y_label": "Daily Count", "height": 480, "width": 900, "template": "plotly_white"}
    }
}
