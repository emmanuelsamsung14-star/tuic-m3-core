import sys
from pathlib import Path
import numpy as np
import pandas as pd
import unittest

# Ensure src is in python path
src_path = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(src_path))

from tuic.preprocessing import TimeSeriesLoader, WindowedDensityEstimator, compute_time_series_metrics


class TestPreprocessing(unittest.TestCase):
    def setUp(self):
        # Generate synthetic regime shift time series
        np.random.seed(42)
        t1 = np.random.normal(loc=10.0, scale=1.0, size=200)  # Regime A
        t2 = np.random.normal(loc=25.0, scale=3.0, size=200)  # Regime B (shift)
        self.series = np.concatenate([t1, t2])
        self.df = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=400, freq="h"), "value": self.series})

    def test_loader(self):
        loader = TimeSeriesLoader(self.df, time_col="timestamp", val_col="value")
        timestamps, values = loader.timestamps, loader.time_series
        self.assertEqual(len(values), 400)
        self.assertFalse(np.isnan(values).any())

    def test_windowed_density_estimator(self):
        estimator = WindowedDensityEstimator(window_size=50, step_size=20, num_bins=50, method="kde")
        indices, distributions = estimator.fit_transform(self.series)
        self.assertGreater(len(distributions), 10)
        self.assertEqual(distributions.shape[1], 50)
        for p in distributions:
            self.assertAlmostEqual(np.sum(p), 1.0, places=4)

    def test_metric_sequence(self):
        estimator = WindowedDensityEstimator(window_size=50, step_size=20, num_bins=50, method="histogram")
        _, distributions = estimator.fit_transform(self.series)
        metrics_df = compute_time_series_metrics(distributions, ref_idx=0, alert_threshold=0.8)
        
        self.assertEqual(len(metrics_df), len(distributions))
        self.assertAlmostEqual(metrics_df.iloc[0]["d_F"], 0.0, places=4)
        self.assertAlmostEqual(metrics_df.iloc[0]["IVF"], 0.0, places=4)
        
        final_ivf = metrics_df.iloc[-1]["IVF"]
        self.assertGreater(final_ivf, 0.5)


if __name__ == "__main__":
    unittest.main()
