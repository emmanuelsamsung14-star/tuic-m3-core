"""
TUIC / Preprocessing & Real Time-Series Ingestion Module

This module provides tools for:
1. Loading raw time-series data (e.g., CSV files from DREAL, INRAE, or environmental sensors).
2. Sliding window density estimation (KDE / Histogram binning over fixed support).
3. Computing metric sequences: Fisher-Rao distance d_F(p_ref, p_t), Fisher Vigilance Index (IVF),
   and Gauge Tension ξ(t) over time.
4. Detecting early warning signals (Lead-Time alerts when IVF > 0.8).
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple, Union
from scipy.stats import gaussian_kde
from tuic.metrics import fisher_rao_distance, fisher_vigilance_index, gauge_tension


class TimeSeriesLoader:
    """
    Ingests and cleans raw time-series data from CSV or DataFrame.
    """
    def __init__(self, data: Union[str, pd.DataFrame], time_col: Optional[str] = None, val_col: str = "value"):
        if isinstance(data, str):
            self.df = pd.read_csv(data)
        elif isinstance(data, pd.DataFrame):
            self.df = data.copy()
        else:
            raise TypeError("Data must be a file path (str) or a pandas DataFrame.")
        
        if time_col and time_col in self.df.columns:
            self.df[time_col] = pd.to_datetime(self.df[time_col])
            self.df = self.df.sort_values(by=time_col).reset_index(drop=True)
            self.time_series = self.df[val_col].values
            self.timestamps = self.df[time_col].values
        else:
            self.time_series = self.df[val_col].values if val_col in self.df.columns else self.df.iloc[:, 0].values
            self.timestamps = np.arange(len(self.time_series))

        # Handle missing values via linear interpolation
        if np.isnan(self.time_series).any():
            s = pd.Series(self.time_series)
            self.time_series = s.interpolate(method='linear').bfill().ffill().values

    def get_series(self) -> Tuple[np.ndarray, np.ndarray]:
        return self.timestamps, self.time_series


class WindowedDensityEstimator:
    """
    Transforms continuous scalar time-series into a sequence of probability distributions
    using sliding windows and Kernel Density Estimation (or histogram binning).
    """
    def __init__(self, window_size: int = 50, step_size: int = 10, num_bins: int = 100, method: str = "kde"):
        self.window_size = window_size
        self.step_size = step_size
        self.num_bins = num_bins
        self.method = method

    def fit_transform(self, series: np.ndarray, support_range: Optional[Tuple[float, float]] = None) -> Tuple[np.ndarray, np.ndarray]:
        """
        Extracts sliding windows and estimates discrete probability distributions over fixed support.
        
        Returns:
            window_indices: Center index/timestamp of each window.
            distributions: Matrix of shape (N_windows, num_bins) representing p_t.
        """
        N = len(series)
        if N < self.window_size:
            raise ValueError(f"Series length ({N}) is smaller than window_size ({self.window_size}).")
        
        if support_range is None:
            margin = 0.1 * (np.max(series) - np.min(series) + 1e-8)
            support_min = np.min(series) - margin
            support_max = np.max(series) + margin
        else:
            support_min, support_max = support_range
            
        support = np.linspace(support_min, support_max, self.num_bins)
        
        window_indices = []
        distributions = []
        
        for start in range(0, N - self.window_size + 1, self.step_size):
            end = start + self.window_size
            window_data = series[start:end]
            center_idx = start + self.window_size // 2
            
            if self.method == "kde":
                if np.std(window_data) < 1e-8:
                    window_data = window_data + np.random.normal(0, 1e-5, size=len(window_data))
                kde = gaussian_kde(window_data)
                p = kde(support)
            elif self.method == "histogram":
                p, _ = np.histogram(window_data, bins=self.num_bins, range=(support_min, support_max), density=False)
            else:
                raise ValueError(f"Unknown method: {self.method}")
            
            p = p / (np.sum(p) + 1e-12)
            distributions.append(p)
            window_indices.append(center_idx)
            
        return np.array(window_indices), np.array(distributions)


def compute_time_series_metrics(
    distributions: np.ndarray,
    ref_idx: int = 0,
    alert_threshold: float = 0.8
) -> pd.DataFrame:
    """
    Computes Fisher-Rao Distance d_F, Fisher Vigilance Index (IVF),
    and Gauge Tension ξ for a sequence of probability distributions.
    
    Args:
        distributions: Matrix of shape (N_windows, num_bins).
        ref_idx: Index of the reference baseline distribution (default: 0).
        alert_threshold: IVF threshold for decohesion warning (default: 0.8).
        
    Returns:
        DataFrame with columns: ['step', 'd_F', 'IVF', 'gauge_tension', 'alert']
    """
    N = len(distributions)
    p_ref = distributions[ref_idx]
    
    results = []
    for t in range(N):
        p_t = distributions[t]
        d_F = fisher_rao_distance(p_ref, p_t)
        ivf = fisher_vigilance_index(d_F)
        xi = gauge_tension(d_F)
        alert = bool(ivf >= alert_threshold)
        
        results.append({
            "step": t,
            "d_F": d_F,
            "IVF": ivf,
            "gauge_tension": xi,
            "alert": alert
        })
        
    return pd.DataFrame(results)
