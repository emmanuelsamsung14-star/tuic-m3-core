"""Cellular U(1) Toric Complex T^2_m (m >= 3)."""
import numpy as np

class ToricComplexU1:
    """U(1) Gauge theory on a 2D Toric cell complex of size m x m."""

    def __init__(self, size: int = 3, seed: int = 42):
        assert size >= 3, "Grid size m must be >= 3 for non-trivial topology."
        self.m = size
        np.random.seed(seed)
        # Horizontal and Vertical edge gauge angles theta_e in [-pi, pi]
        self.theta_h = np.random.uniform(-np.pi, np.pi, (size, size))
        self.theta_v = np.random.uniform(-np.pi, np.pi, (size, size))

    def compute_face_energy(self) -> float:
        """Compute face curvature energy E_face = sum_f |1 - W(f)|^2."""
        total_energy = 0.0
        for i in range(self.m):
            for j in range(self.m):
                i_next = (i + 1) % self.m
                j_next = (j + 1) % self.m
                # Plaquette holonomy angle theta_f
                theta_f = (
                    self.theta_h[i, j]
                    + self.theta_v[i, j_next]
                    - self.theta_h[i_next, j]
                    - self.theta_v[i, j]
                )
                W_f = np.exp(1j * theta_f)
                total_energy += np.abs(1.0 - W_f) ** 2
        return float(total_energy)

    def apply_gauge_transformation(self, alpha: np.ndarray):
        """Apply site gauge transformation g_u = exp(i * alpha_u): theta_{uv} -> theta_{uv} + alpha_u - alpha_v."""
        for i in range(self.m):
            for j in range(self.m):
                i_next = (i + 1) % self.m
                j_next = (j + 1) % self.m
                self.theta_h[i, j] += alpha[i, j] - alpha[i, j_next]
                self.theta_v[i, j] += alpha[i, j] - alpha[i_next, j]

    def compute_cycle_holonomies(self) -> tuple[float, float]:
        """Compute non-contractible loop holonomies W(gamma_x) and W(gamma_y)."""
        theta_x = np.sum(self.theta_h[0, :])
        theta_y = np.sum(self.theta_v[:, 0])
        return float(np.angle(np.exp(1j * theta_x))), float(np.angle(np.exp(1j * theta_y)))
