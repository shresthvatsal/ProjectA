"""
HTML builder module.
Aggregates multiple graphs into a single dashboard HTML page.
"""

from pathlib import Path
from logging import getLogger
from datetime import datetime

logger = getLogger("dashboard")


class HTMLBuilder:
    """Builds a complete dashboard HTML from multiple graphs."""
    
    def __init__(self, dashboard_title="Data Monitoring Dashboard"):
        """
        Initialize HTML builder.
        
        Args:
            dashboard_title: Title of the dashboard
        """
        self.dashboard_title = dashboard_title
        self.graphs = []
        self.anomaly_summary = []
    
    def add_graph(self, graph_html, metric_name, anomaly_info=None):
        """
        Add a graph to the dashboard.
        
        Args:
            graph_html: HTML string of the graph
            metric_name: Name of the metric
            anomaly_info: Dictionary with anomaly detection results
        """
        self.graphs.append({
            "html": graph_html,
            "name": metric_name,
            "anomaly_info": anomaly_info
        })
        
        if anomaly_info and anomaly_info.get("anomalies"):
            self.anomaly_summary.append({
                "metric": metric_name,
                "count": len(anomaly_info.get("anomalies", [])),
                "details": anomaly_info
            })
        
        logger.info(f"Added graph: {metric_name}")
    
    def build_html(self):
        """
        Build the complete dashboard HTML.
        
        Returns:
            HTML string
        """
        try:
            html_parts = []
            
            # HTML header
            html_parts.append(self._build_header())
            
            # Anomaly summary section
            if self.anomaly_summary:
                html_parts.append(self._build_anomaly_summary())
            
            # Main content
            html_parts.append('<div class="container">')
            html_parts.append('<div class="graphs-grid">')
            
            for graph in self.graphs:
                html_parts.append(self._build_graph_section(
                    graph["name"],
                    graph["html"],
                    graph["anomaly_info"]
                ))
            
            html_parts.append('</div></div>')
            
            # Footer
            html_parts.append(self._build_footer())
            
            html_content = '\n'.join(html_parts)
            logger.info(f"Dashboard HTML built with {len(self.graphs)} graphs")
            return html_content
        
        except Exception as e:
            logger.error(f"Error building dashboard HTML: {e}")
            raise
    
    def save_html(self, output_path="outputs/dashboard.html"):
        """
        Build and save the dashboard HTML.
        
        Args:
            output_path: Path to save the HTML file
            
        Returns:
            Path to saved file
        """
        try:
            output_path = Path(output_path)
            output_path.parent.mkdir(parents=True, exist_ok=True)
            
            html_content = self.build_html()
            
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            logger.info(f"Dashboard saved to {output_path}")
            return str(output_path)
        
        except Exception as e:
            logger.error(f"Error saving dashboard: {e}")
            raise
    
    def _build_header(self):
        """Build HTML header."""
        return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.dashboard_title}</title>
    <script src="https://cdn.plot.ly/plotly-latest.min.js"></script>
    <style>
        {{
            * {{
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }}

            body {{
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                background: #f4f6f8;
                min-height: 100vh;
                padding: 28px;
                -webkit-font-smoothing: antialiased;
            }}

            .header {{
                background: linear-gradient(90deg, #0b3d91 0%, #1e90ff 100%);
                color: #fff;
                padding: 22px 24px;
                border-radius: 12px;
                box-shadow: 0 8px 20px rgba(11,61,145,0.12);
                margin-bottom: 22px;
            }}

            .header h1 {{
                color: #ffffff;
                font-size: 20px;
                margin-bottom: 4px;
                font-weight: 700;
            }}

            .header p {{
                color: rgba(255,255,255,0.9);
                font-size: 13px;
            }}

            .container {{
                max-width: 1280px;
                margin: 0 auto;
            }}

            .anomaly-alert {{
                background: #fffef6;
                border-left: 4px solid #ffb020;
                padding: 14px;
                border-radius: 8px;
                margin-bottom: 18px;
            }}

            .anomaly-alert h2 {{
                color: #8a5a00;
                margin-bottom: 10px;
                font-size: 15px;
            }}

            .anomaly-item {{
                background: white;
                padding: 10px;
                margin: 6px 0;
                border-radius: 6px;
                border-left: 3px solid #e85b5b;
                font-size: 13px;
            }}

            .anomaly-item strong {{
                color: #e85b5b;
            }}

            .graphs-grid {{
                display: grid;
                grid-template-columns: 1fr;
                gap: 14px;
                margin-bottom: 26px;
            }}

            @media (min-width: 900px) {{
                .graphs-grid {{
                    grid-template-columns: repeat(2, 1fr);
                    gap: 16px;
                }}
            }}

            @media (min-width: 1400px) {{
                .graphs-grid {{
                    grid-template-columns: repeat(3, 1fr);
                    gap: 18px;
                }}
            }}

            .graph-card {{
                background: #ffffff;
                border-radius: 8px;
                box-shadow: 0 6px 18px rgba(16,24,40,0.06);
                overflow: hidden;
                border: 1px solid rgba(16,24,40,0.04);
            }}

            .graph-title {{
                background: transparent;
                padding: 10px 12px;
                border-bottom: 1px solid rgba(16,24,40,0.04);
                font-weight: 700;
                color: #0f172a;
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 12px;
            }}

            .graph-title .metric-name {{
                font-size: 14px;
            }}

            .graph-title .metric-label {{
                font-size:11px;
                color:#6b7280;
                margin-top:2px;
                font-weight:500;
            }}

            .graph-content {{
                padding: 8px;
            }}

            .deviation-badge {{
                font-size:12px;
                color:#374151;
                opacity:0.9;
            }}

            .footer {{
                background: transparent;
                padding: 18px;
                border-radius: 8px;
                text-align: center;
                color: #94a3b8;
                font-size: 13px;
                margin-top: 20px;
            }}
        }}
    </style>
</head>
<body>
    <div class="header">
        <h1>📊 {self.dashboard_title}</h1>
        <p>Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
    </div>
"""
    
    def _build_anomaly_summary(self):
        """Build anomaly summary section."""
        html_parts = ['<div class="anomaly-alert">']
        html_parts.append('<h2>⚠️ Anomalies Detected</h2>')
        
        for item in self.anomaly_summary:
            html_parts.append(f"""
            <div class="anomaly-item">
                <strong>{item['metric']}</strong>: {item['count']} anomaly(ies) detected
            </div>
            """)
        
        html_parts.append('</div>')
        return '\n'.join(html_parts)
    
    def _build_graph_section(self, metric_name, graph_html, anomaly_info):
        """Build a single graph section."""
        # Compute a brief deviation summary when possible
        deviation_html = ''
        try:
            if anomaly_info and anomaly_info.get('anomalies') and anomaly_info.get('mean'):
                mean = anomaly_info.get('mean')
                max_pct = 0
                for a in anomaly_info.get('anomalies'):
                    try:
                        val = float(a.get('value', 0))
                        if mean and mean != 0:
                            pct = abs(val - mean) / abs(mean) * 100.0
                        else:
                            pct = 100.0
                        if pct > max_pct:
                            max_pct = pct
                    except Exception:
                        continue

                if max_pct > 0:
                    deviation_html = f'<div style="font-size:12px;color:#666;">Deviation: <strong style="color:#dc3545;">{round(max_pct,2)}%</strong></div>'
        except Exception:
            deviation_html = ''

        title_right = ''
        if anomaly_info and anomaly_info.get('anomalies'):
            title_right = f'<span style="color:#dc3545; font-weight:600;">⚠️ {len(anomaly_info.get("anomalies"))}</span>'

        html_parts = [
            '<div class="graph-card">',
            f'<div class="graph-title">',
            f'<div style="display:inline-block;">',
            f'<div class="metric-name">{metric_name}</div>',
            f'<div class="metric-label">Time series · Daily</div>',
            f'<div style="font-size:12px;color:#666;margin-top:6px;">{deviation_html}</div>',
            '</div>',
            f'<div style="min-width:80px;text-align:right;">{title_right}</div>',
            '</div>',
            '<div class="graph-content">',
            graph_html,
            '</div>',
            '</div>'
        ]

        return '\n'.join(html_parts)
    
    def _build_footer(self):
        """Build HTML footer."""
        return """
    <div class="footer">
        <p>Data Monitoring Dashboard • Generated automatically</p>
    </div>
</body>
</html>
"""
