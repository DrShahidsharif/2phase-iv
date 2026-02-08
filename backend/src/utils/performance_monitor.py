"""
Performance Monitoring Utilities for AI Response Times

This module provides utilities for monitoring and tracking AI response times
and performance metrics in the Todo application.
"""

import time
import logging
from typing import Callable, Any, Dict, Optional
from functools import wraps
from datetime import datetime

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class PerformanceMonitor:
    """
    A utility class for monitoring and tracking performance metrics,
    particularly AI response times.
    """

    def __init__(self):
        self.metrics = []

    def record_metric(self,
                     operation: str,
                     duration: float,
                     success: bool = True,
                     details: Optional[Dict[str, Any]] = None):
        """
        Record a performance metric.

        Args:
            operation: Name of the operation being measured
            duration: Duration of the operation in seconds
            success: Whether the operation was successful
            details: Additional details about the operation
        """
        metric = {
            "operation": operation,
            "duration": duration,
            "success": success,
            "timestamp": datetime.utcnow(),
            "details": details or {}
        }

        self.metrics.append(metric)

        # Log the metric
        status = "SUCCESS" if success else "FAILED"
        logger.info(f"PERFORMANCE METRIC - {operation}: {duration:.3f}s [{status}]")

    def get_average_duration(self, operation: str) -> Optional[float]:
        """
        Get the average duration for a specific operation.

        Args:
            operation: Name of the operation

        Returns:
            Average duration in seconds, or None if no metrics exist
        """
        relevant_metrics = [m for m in self.metrics if m["operation"] == operation]

        if not relevant_metrics:
            return None

        total_duration = sum(m["duration"] for m in relevant_metrics)
        return total_duration / len(relevant_metrics)

    def get_recent_metrics(self, operation: str, limit: int = 10) -> list:
        """
        Get recent metrics for a specific operation.

        Args:
            operation: Name of the operation
            limit: Number of recent metrics to return

        Returns:
            List of recent metrics
        """
        relevant_metrics = [m for m in self.metrics if m["operation"] == operation]
        return relevant_metrics[-limit:]

    def get_performance_summary(self) -> Dict[str, Any]:
        """
        Get a summary of all performance metrics.

        Returns:
            Dictionary with performance summary
        """
        if not self.metrics:
            return {"total_operations": 0}

        operations = set(m["operation"] for m in self.metrics)
        summary = {"total_operations": len(self.metrics)}

        for operation in operations:
            op_metrics = [m for m in self.metrics if m["operation"] == operation]
            successful_ops = [m for m in op_metrics if m["success"]]

            if successful_ops:
                avg_duration = sum(m["duration"] for m in successful_ops) / len(successful_ops)
                summary[operation] = {
                    "count": len(op_metrics),
                    "successful": len(successful_ops),
                    "failure_rate": (len(op_metrics) - len(successful_ops)) / len(op_metrics),
                    "avg_duration": avg_duration,
                    "min_duration": min(m["duration"] for m in successful_ops),
                    "max_duration": max(m["duration"] for m in successful_ops)
                }

        return summary


def monitor_performance(operation_name: str):
    """
    Decorator to monitor the performance of a function.

    Args:
        operation_name: Name of the operation being monitored
    """
    def decorator(func: Callable) -> Callable:
        @wraps(func)
        async def wrapper(*args, **kwargs):
            start_time = time.time()
            performance_monitor = getattr(wrapper, '_monitor', None)

            if performance_monitor is None:
                # Create a global monitor instance if not exists
                from ..services.ai_client import GroqAIClient
                # We'll use a global instance - in a real app this would be dependency injected
                performance_monitor = PerformanceMonitor()
                setattr(wrapper, '_monitor', performance_monitor)

            try:
                result = await func(*args, **kwargs)
                duration = time.time() - start_time
                performance_monitor.record_metric(
                    operation=operation_name,
                    duration=duration,
                    success=True
                )
                return result
            except Exception as e:
                duration = time.time() - start_time
                performance_monitor.record_metric(
                    operation=operation_name,
                    duration=duration,
                    success=False,
                    details={"error": str(e)}
                )
                raise

        return wrapper
    return decorator


# Global performance monitor instance
global_performance_monitor = PerformanceMonitor()


def get_global_monitor() -> PerformanceMonitor:
    """
    Get the global performance monitor instance.

    Returns:
        Global PerformanceMonitor instance
    """
    return global_performance_monitor