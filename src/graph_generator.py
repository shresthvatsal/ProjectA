"""
Graph generator module.
Creates interactive Plotly visualizations.
"""

import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path
from logging import getLogger

logger = getLogger("dashboard")


class GraphGenerator:
    """Generates interactive graphs using Plotly."""
    
    def __init__(self, output_dir="outputs/graphs"):
        """
        Initialize graph generator.
        
        Args:
            output_dir: Directory to save graph HTML files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)
    
    def create_line_chart(self, data, x_col, y_col, title="", x_label="", y_label="",
                         height=360, width=640, template="plotly_white", 
                         anomalies=None, show_anomalies=True, y2_col=None):
        """
        Create a line chart.
        
        Args:
            data: List of dictionaries or DataFrame
            x_col: Column name for X-axis
            y_col: Column name for Y-axis
            title: Chart title
            x_label: X-axis label
            y_label: Y-axis label
            height: Chart height in pixels
            width: Chart width in pixels
            template: Plotly template
            anomalies: Dictionary with anomaly detection results
            show_anomalies: Whether to highlight anomalies
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = go.Figure()
            
            # Extract x and y values
            x_values = [row[x_col] for row in data]
            y_values = [float(row[y_col]) for row in data]
            # Optional second series (e.g., average)
            y2_values = None
            if y2_col and y2_col in data[0]:
                try:
                    y2_values = [float(row[y2_col]) for row in data]
                except Exception:
                    y2_values = None
            
            # Add main line
            fig.add_trace(go.Scatter(
                x=x_values,
                y=y_values,
                mode='lines+markers',
                name='Data',
                line=dict(color='#0b84ff', width=3),
                marker=dict(size=6, color='#0b84ff', line=dict(width=1, color='#ffffff'))
            ))
            
            # Add anomalies if present
            if anomalies and show_anomalies and anomalies.get("anomalies"):
                anomaly_x = []
                anomaly_y = []
                for anomaly in anomalies["anomalies"]:
                    idx = anomaly["index"]
                    anomaly_x.append(x_values[idx])
                    anomaly_y.append(y_values[idx])
                
                fig.add_trace(go.Scatter(
                    x=anomaly_x,
                    y=anomaly_y,
                    mode='markers',
                    name='Anomalies',
                    marker=dict(size=12, color='#ff4d4f', symbol='star', line=dict(width=1, color='#7a0000'))
                ))
            
            # Add second series if present
            if y2_values:
                fig.add_trace(go.Scatter(
                    x=x_values,
                    y=y2_values,
                    mode='lines',
                    name='Average',
                    line=dict(color='#ff9f1c', width=2, dash='dash')
                ))

            # Update layout
            fig.update_layout(
                title=title,
                xaxis_title=x_label,
                yaxis_title=y_label,
                height=height,
                width=width,
                template=template,
                hovermode='x unified',
                xaxis=dict(type='date'),
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#0f172a'),
                showlegend=True
            )
            
            # Add range slider and selector for time-series zooming
            try:
                fig.update_layout(
                    xaxis=dict(
                        rangeselector=dict(
                            buttons=list([
                                dict(count=7, label='7d', step='day', stepmode='backward'),
                                dict(count=1, label='1m', step='month', stepmode='backward'),
                                dict(count=3, label='3m', step='month', stepmode='backward'),
                                dict(step='all')
                            ])
                        ),
                        rangeslider=dict(visible=True),
                        type='date'
                    )
                )
            except Exception:
                pass

            logger.info(f"Line chart created: {title}")
            return fig
        
        except Exception as e:
            logger.error(f"Error creating line chart: {e}")
            raise
    
    def create_bar_chart(self, data, x_col, y_col, title="", x_label="", y_label="",
                        height=500, width=1000, template="plotly_white",
                        anomalies=None, show_anomalies=True):
        """
        Create a bar chart.
        
        Args:
            data: List of dictionaries or DataFrame
            x_col: Column name for X-axis (categories)
            y_col: Column name for Y-axis (values)
            title: Chart title
            x_label: X-axis label
            y_label: Y-axis label
            height: Chart height in pixels
            width: Chart width in pixels
            template: Plotly template
            anomalies: Dictionary with anomaly detection results
            show_anomalies: Whether to highlight anomalies
            
        Returns:
            Plotly Figure object
        """
        try:
            fig = go.Figure()
            
            # Extract x and y values
            x_values = [row[x_col] for row in data]
            y_values = [float(row[y_col]) for row in data]
            
            # Determine colors based on anomalies
            colors = ['#1f77b4'] * len(y_values)
            if anomalies and show_anomalies and anomalies.get("anomalies"):
                for anomaly in anomalies["anomalies"]:
                    colors[anomaly["index"]] = 'red'
            
            # Add bar trace
            fig.add_trace(go.Bar(
                x=x_values,
                y=y_values,
                marker=dict(color=colors),
                name='Value'
            ))
            
            # Update layout
            fig.update_layout(
                title=title,
                xaxis_title=x_label,
                yaxis_title=y_label,
                height=height,
                width=width,
                template=template,
                hovermode='x unified',
                showlegend=False
            )
            
            logger.info(f"Bar chart created: {title}")
            return fig
        
        except Exception as e:
            logger.error(f"Error creating bar chart: {e}")
            raise
    
    def save_html(self, fig, filename):
        """
        Save figure as standalone HTML file.
        
        Args:
            fig: Plotly Figure object
            filename: Name of the HTML file (without extension)
            
        Returns:
            Path to saved file
        """
        try:
            output_path = self.output_dir / f"{filename}.html"
            # Use to_html to inject a config that enables good download defaults
            html = fig.to_html(include_plotlyjs='cdn', full_html=True, config={
                'toImageButtonOptions': {
                    'format': 'png',
                    'filename': filename,
                    'height': 800,
                    'width': 1200,
                    'scale': 2
                }
            })
            with open(output_path, 'w', encoding='utf-8') as f:
                f.write(html)
            logger.info(f"Saved graph to {output_path}")
            return str(output_path)
        
        except Exception as e:
            logger.error(f"Error saving HTML: {e}")
            raise
    
    def get_html_string(self, fig, include_plotlyjs='cdn'):
        """
        Get HTML string of the figure (for embedding in dashboard).
        
        Args:
            fig: Plotly Figure object
            include_plotlyjs: How to include Plotly JS ('cdn', 'inline', False)
            
        Returns:
            HTML string
        """
        try:
            # Return HTML string with download button options enabled
            return fig.to_html(include_plotlyjs=include_plotlyjs, div_id=None, config={
                'toImageButtonOptions': {
                    'format': 'png',
                    'filename': 'chart',
                    'height': 800,
                    'width': 1200,
                    'scale': 2
                }
            })
        except Exception as e:
            logger.error(f"Error generating HTML string: {e}")
            raise
