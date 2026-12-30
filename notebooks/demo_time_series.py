"""
TUIC / M3 Engine - Real Time-Series Ingestion & Early Warning Demonstration
"""

import sys
from pathlib import Path
import numpy as np
import pandas as pd

# Add src to sys.path
src_path = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(src_path))

from tuic.preprocessing import TimeSeriesLoader, WindowedDensityEstimator, compute_time_series_metrics

def main():
    print("=" * 65)
    print(" TUIC / M3 Engine - Real Time-Series Ingestion Demonstration")
    print("=" * 65)
    
    # 1. Simulate hydrological / environmental time series with regime shift
    np.random.seed(42)
    n_samples = 500
    dates = pd.date_range("2023-01-01", periods=n_samples, freq="D")
    
    # Baseline regime (quiet river flow)
    flow_baseline = np.random.normal(loc=15.0, scale=2.0, size=300)
    # Stressed regime (drought / extreme variance & shift)
    flow_drought = np.random.normal(loc=4.0, scale=4.5, size=200)
    series_values = np.concatenate([flow_baseline, flow_drought])
    
    raw_df = pd.DataFrame({"date": dates, "discharge_m3s": series_values})
    
    # 2. Load and preprocess using TimeSeriesLoader
    loader = TimeSeriesLoader(raw_df, time_col="date", val_col="discharge_m3s")
    timestamps, values = loader.get_series()
    print(f"[Ingestion] Loaded {len(values)} daily data points from 2023 to 2024.")
    
    # 3. Apply Sliding Window KDE Density Estimation
    estimator = WindowedDensityEstimator(window_size=60, step_size=10, num_bins=100, method="kde")
    window_indices, distributions = estimator.fit_transform(values)
    print(f"[Density Estimation] Extracted {len(distributions)} probability distributions (window_size=60, step=10).")
    
    # 4. Compute Fisher-Rao metrics sequence
    metrics_df = compute_time_series_metrics(distributions, ref_idx=0, alert_threshold=0.8)
    
    # Map back dates
    metrics_df["date"] = [timestamps[idx] for idx in window_indices]
    
    print("\n[Metrics Output Sample]:")
    print(metrics_df[["step", "date", "d_F", "IVF", "gauge_tension", "alert"]].iloc[[0, 10, 25, 35, -1]].to_string(index=False))
    
    alerts = metrics_df[metrics_df["alert"]]
    print(f"\n[Early Warning Summary]: Total decohesion alerts (IVF >= 0.8): {len(alerts)}")
    if not alerts.empty:
        first_alert_date = alerts.iloc[0]["date"]
        print(f" -> First critical tipping point alert detected on: {pd.to_datetime(first_alert_date).strftime('%Y-%m-%d')}")
    print("=" * 65)

if __name__ == "__main__":
    main()
