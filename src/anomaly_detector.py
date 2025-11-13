"""
Anomaly detection module.
Detects statistical anomalies in data using various methods.
"""

import statistics
from logging import getLogger

logger = getLogger("dashboard")


class AnomalyDetector:
    """Detects anomalies in numeric data."""
    
    @staticmethod
    def zscore_detection(data, threshold=2.0, min_data_points=3):
        """
        Detect anomalies using Z-score method.
        
        Args:
            data: List of numeric values
            threshold: Z-score threshold (e.g., 2.0 for 2 standard deviations)
            min_data_points: Minimum data points required
            
        Returns:
            Dictionary with anomalies and metadata
        """
        try:
            if len(data) < min_data_points:
                logger.warning(f"Insufficient data points for Z-score detection: {len(data)} < {min_data_points}")
                return {
                    "anomalies": [],
                    "method": "zscore",
                    "threshold": threshold,
                    "mean": None,
                    "std_dev": None,
                    "message": "Insufficient data"
                }
            
            # Calculate mean and standard deviation
            mean = statistics.mean(data)
            std_dev = statistics.stdev(data)
            
            if std_dev == 0:
                logger.warning("Standard deviation is 0, no anomalies detected")
                return {
                    "anomalies": [],
                    "method": "zscore",
                    "threshold": threshold,
                    "mean": mean,
                    "std_dev": std_dev,
                    "message": "No variation in data"
                }
            
            # Find anomalies
            anomalies = []
            for i, value in enumerate(data):
                zscore = abs((value - mean) / std_dev)
                if zscore > threshold:
                    anomalies.append({
                        "index": i,
                        "value": value,
                        "zscore": round(zscore, 2),
                        "deviation": round(abs(value - mean), 2)
                    })
            
            return {
                "anomalies": anomalies,
                "method": "zscore",
                "threshold": threshold,
                "mean": round(mean, 2),
                "std_dev": round(std_dev, 2),
                "count": len(anomalies),
                "message": f"Found {len(anomalies)} anomaly(ies)"
            }
        
        except Exception as e:
            logger.error(f"Error in Z-score detection: {e}")
            raise
    
    @staticmethod
    def iqr_detection(data, multiplier=1.5, min_data_points=3):
        """
        Detect anomalies using Interquartile Range (IQR) method.
        
        Args:
            data: List of numeric values
            multiplier: IQR multiplier (1.5 for standard, 3.0 for extreme)
            min_data_points: Minimum data points required
            
        Returns:
            Dictionary with anomalies and metadata
        """
        try:
            if len(data) < min_data_points:
                logger.warning(f"Insufficient data points for IQR detection: {len(data)} < {min_data_points}")
                return {
                    "anomalies": [],
                    "method": "iqr",
                    "multiplier": multiplier,
                    "q1": None,
                    "q3": None,
                    "message": "Insufficient data"
                }
            
            # Sort data
            sorted_data = sorted(data)
            n = len(sorted_data)
            
            # Calculate quartiles
            q1_idx = n // 4
            q3_idx = (3 * n) // 4
            q1 = sorted_data[q1_idx]
            q3 = sorted_data[q3_idx]
            
            iqr = q3 - q1
            
            if iqr == 0:
                logger.warning("IQR is 0, no anomalies detected")
                return {
                    "anomalies": [],
                    "method": "iqr",
                    "multiplier": multiplier,
                    "q1": q1,
                    "q3": q3,
                    "message": "No variation in data"
                }
            
            # Calculate bounds
            lower_bound = q1 - (multiplier * iqr)
            upper_bound = q3 + (multiplier * iqr)
            
            # Find anomalies
            anomalies = []
            for i, value in enumerate(data):
                if value < lower_bound or value > upper_bound:
                    anomalies.append({
                        "index": i,
                        "value": value,
                        "type": "low" if value < lower_bound else "high",
                        "bound": lower_bound if value < lower_bound else upper_bound
                    })
            
            return {
                "anomalies": anomalies,
                "method": "iqr",
                "multiplier": multiplier,
                "q1": round(q1, 2),
                "q3": round(q3, 2),
                "iqr": round(iqr, 2),
                "lower_bound": round(lower_bound, 2),
                "upper_bound": round(upper_bound, 2),
                "count": len(anomalies),
                "message": f"Found {len(anomalies)} anomaly(ies)"
            }
        
        except Exception as e:
            logger.error(f"Error in IQR detection: {e}")
            raise
    
    @staticmethod
    def detect(data, method="zscore", **kwargs):
        """
        Detect anomalies using specified method.
        
        Args:
            data: List of numeric values
            method: Detection method ("zscore" or "iqr")
            **kwargs: Method-specific parameters
            
        Returns:
            Dictionary with anomalies and metadata
        """
        if method == "zscore":
            return AnomalyDetector.zscore_detection(data, **kwargs)
        elif method == "iqr":
            return AnomalyDetector.iqr_detection(data, **kwargs)
        else:
            raise ValueError(f"Unknown anomaly detection method: {method}")
