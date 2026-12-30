"""
TUIC Core Package - Information Geometry & Gauge Metrics
"""

from tuic.metrics import (
    hellinger_embedding,
    fisher_rao_distance,
    fisher_vigilance_index,
    gauge_tension,
)
from tuic.geometry import (
    ScaleCommutator,
)
from tuic.preprocessing import (
    TimeSeriesLoader,
    WindowedDensityEstimator,
    compute_time_series_metrics,
)

__all__ = [
    "hellinger_embedding",
    "fisher_rao_distance",
    "fisher_vigilance_index",
    "gauge_tension",
    "ScaleCommutator",
    "TimeSeriesLoader",
    "WindowedDensityEstimator",
    "compute_time_series_metrics",
]
