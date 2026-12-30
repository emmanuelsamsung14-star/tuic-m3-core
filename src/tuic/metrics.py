"""Statistical Information Geometry & Gauge Metrology."""
import numpy as np

def hellinger_embedding(p: np.ndarray) -> np.ndarray:
    """Project probability distribution p onto the unit sphere S^inf via Hellinger mapping."""
    p_clean = np.maximum(p, 0.0)
    norm = np.sum(p_clean)
    if norm > 0:
        p_clean = p_clean / norm
    return np.sqrt(p_clean)

def bhattacharyya_coefficient(p: np.ndarray, q: np.ndarray) -> float:
    """Compute Bhattacharyya affinity coefficient BC(p, q) in [0, 1]."""
    psi_p = hellinger_embedding(p)
    psi_q = hellinger_embedding(q)
    bc = float(np.sum(psi_p * psi_q))
    return np.clip(bc, 0.0, 1.0)

def fisher_rao_distance(p: np.ndarray, q: np.ndarray) -> float:
    """Compute Fisher-Rao geodesic distance d_F(p, q) in [0, pi]."""
    bc = bhattacharyya_coefficient(p, q)
    return float(2.0 * np.arccos(bc))

def fisher_vigilance_index(d_F: float) -> float:
    """Compute normalized Fisher Vigilance Index IVF = d_F / pi in [0, 1]."""
    return float(d_F / np.pi)

def gauge_tension(theta: float) -> float:
    """Compute Euler Gauge Tension xi = |e^{i*theta} + 1| in [0, 2]."""
    z = np.exp(1j * theta) + 1.0
    return float(np.abs(z))
