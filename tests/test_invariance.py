"""Unit tests for U(1) Gauge Invariance and Fisher-Rao Metric Bounds."""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

import numpy as np
from tuic.metrics import fisher_rao_distance, fisher_vigilance_index, gauge_tension
from m3_engine.toric_complex import ToricComplexU1
from m3_engine.riemannian import minimize_face_energy

def test_fisher_rao_pi_bound():
    p = np.array([1.0, 0.0, 0.0])
    q = np.array([0.0, 1.0, 0.0])
    d_F = fisher_rao_distance(p, q)
    assert np.isclose(d_F, np.pi)
    assert np.isclose(fisher_vigilance_index(d_F), 1.0)

def test_gauge_tension_euler():
    assert np.isclose(gauge_tension(np.pi), 0.0)
    assert np.isclose(gauge_tension(0.0), 2.0)

def test_u1_gauge_invariance_face_energy():
    torus = ToricComplexU1(size=3, seed=123)
    e_initial = torus.compute_face_energy()
    
    alpha = np.random.uniform(-np.pi, np.pi, (3, 3))
    torus.apply_gauge_transformation(alpha)
    e_after = torus.compute_face_energy()
    
    assert np.isclose(e_initial, e_after)

def test_riemannian_descent_relaxation():
    torus = ToricComplexU1(size=3, seed=42)
    history = minimize_face_energy(torus, steps=150, lr=0.1)
    assert history[-1] < history[0]

if __name__ == "__main__":
    test_fisher_rao_pi_bound()
    test_gauge_tension_euler()
    test_u1_gauge_invariance_face_energy()
    test_riemannian_descent_relaxation()
    print("All 4 unit tests passed successfully!")
