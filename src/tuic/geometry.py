"""Scale Relativity & Multiscale Commutator Operators."""
import numpy as np

class ScaleCommutator:
    """Computes the scale transition commutator K_{eps, eps'} = tau_{eps->eps'} H_eps - H_eps' tau_{eps->eps'}."""

    def __init__(self, dim: int):
        self.dim = dim

    def compute_norm(self, H_eps: np.ndarray, H_eps_prime: np.ndarray, tau: np.ndarray) -> float:
        """Compute norm of scale symmetry breaking commutator ||K_{eps, eps'}||."""
        K = tau @ H_eps - H_eps_prime @ tau
        return float(np.linalg.norm(K, ord=2))
