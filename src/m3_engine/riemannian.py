"""Riemannian Gradient Descent for U(1) Flatness Relaxation."""
import numpy as np
from .toric_complex import ToricComplexU1

def minimize_face_energy(complex_u1: ToricComplexU1, steps: int = 200, lr: float = 0.05) -> list[float]:
    """Perform gradient descent on edge phase variables to minimize E_face."""
    history = []
    m = complex_u1.m

    for step in range(steps):
        energy = complex_u1.compute_face_energy()
        history.append(energy)
        if energy < 1e-10:
            break

        grad_h = np.zeros_like(complex_u1.theta_h)
        grad_v = np.zeros_like(complex_u1.theta_v)

        for i in range(m):
            for j in range(m):
                i_next = (i + 1) % m
                j_next = (j + 1) % m
                theta_f = (
                    complex_u1.theta_h[i, j]
                    + complex_u1.theta_v[i, j_next]
                    - complex_u1.theta_h[i_next, j]
                    - complex_u1.theta_v[i, j]
                )
                # d/d(theta_f) |1 - e^{i theta_f}|^2 = 2 * sin(theta_f)
                dE_dtheta_f = 2.0 * np.sin(theta_f)

                grad_h[i, j] += dE_dtheta_f
                grad_v[i, j_next] += dE_dtheta_f
                grad_h[i_next, j] -= dE_dtheta_f
                grad_v[i, j] -= dE_dtheta_f

        complex_u1.theta_h -= lr * grad_h
        complex_u1.theta_v -= lr * grad_v

    return history
