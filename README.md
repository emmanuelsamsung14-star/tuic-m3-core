# TUIC-M3-Core: Unified Theory of Informational Gauge & M3 DGA Engine

## 📌 Overview

**`tuic-m3-core`** is the reference scientific implementation of the **Unified Theory of Informational Gauge (TUIC)** and the **M3 Curved Differential Graded Algebra (CDGA)**.

This repository provides reproducible code for:
- **Statistical Information Geometry**: Hellinger embedding, Fisher-Rao geodesic distance $d_F \in [0, \pi]$, Fisher Vigilance Index ($IVF = d_F/\pi$), and Gauge Tension $\xi = |e^{i\theta} + 1|$.
- **M3 CDGA Engine**: Combinatorial non-differentiable coboundary operators $\delta_n$, curvature tensor $\Omega_{abc} = \tau_{bc}\tau_{ab} - \tau_{ac}$, Bianchi identity $\delta_2\Omega = 0$, and the Maurer-Cartan equation $\delta_1 A + A \smile A + \Omega = 0$.
- **Milestone C (Jalon C)**: Riemannian gradient descent of $U(1)$ gauge fields on cellular torus complexes $T^2_m$ ($m \ge 3$), validating local flatness ($\mathcal{E}_{\text{face}} \to 0$) under exact gauge invariance $U(1)^{|V|}$.

---

## 📐 Mathematical Architecture

### 1. Information Geometry & The $\pi$-Bound
For probability distributions $p, q \in \mathcal{P}(\Omega)$, the Hellinger mapping embeds state distributions onto the unit sphere $S^\infty \subset L^2$:
$$\psi(p) = \sqrt{p}$$
The Fisher-Rao geodesic distance is strictly bounded by $\pi$:
$$d_F(p, q) = 2 \arccos \int_\Omega \sqrt{p(x)q(x)} \, d\mu \quad \in [0, \pi]$$
Extremal distinction ($d_F \to \pi$) signals structural decohesion ($\Omega$-Singularity).

### 2. M3 CDGA & Curvature Anomalies
On chain morphism spaces $\mathrm{Hom}(E_a, E_b)$, the non-nilpotent coboundary operator satisfies:
$$\delta_{n+1} \delta_n \chi = \mathcal{K}_\Omega^{(n)} \chi = [\Omega, \chi]_\smile$$
where curvature is defined by non-functorial transport composition defect:
$$\Omega_{abc} = \tau_{bc}\tau_{ab} - \tau_{ac}$$

---

## 🚀 Quickstart

### Installation

```bash
git clone tuic-m3-core
cd tuic-m3-core
pip install -e .
```

### Run Jalon C Simulation (Torus $T^2_3$)

```python
from tuic.m3_engine.toric_complex import ToricComplexU1
from tuic.m3_engine.riemannian import minimize_face_energy

# Initialize a 3x3 Torus with U(1) gauge fields
torus = ToricComplexU1(size=3)
print(f"Initial Face Energy: {torus.compute_face_energy():.6f}")

# Execute Riemannian gradient descent
history = minimize_face_energy(torus, steps=200, lr=0.05)
print(f"Final Face Energy: {torus.compute_face_energy():.6e}")

# Verify Non-contractible cycle holonomies (Monodromy)
wx, wy = torus.compute_cycle_holonomies()
print(f"Non-contractible Holonomies W(gamma_x): {wx:.4f}, W(gamma_y): {wy:.4f}")
```

### Run Tests

```bash
pytest tests/
```

---

## 📂 Repository Structure

```text
tuic-m3-core/
├── README.md                 # Project Overview & Quickstart
├── LICENSE                   # MIT License
├── pyproject.toml            # Package configuration & dependencies
├── docs/
│   └── M3_DGA_Structure.md   # Mathematical specification of M3 CDGA
├── src/
│   ├── tuic/
│   │   ├── __init__.py
│   │   ├── metrics.py        # Fisher-Rao, IVF (d_F / π), Tension ξ
│   │   └── geometry.py       # Hellinger embedding & scale commutators
│   └── m3_engine/
│       ├── __init__.py
│       ├── toric_complex.py  # U(1) Toric complex cell structures (T²_m)
│       └── riemannian.py     # Riemannian descent & U(1) gauge invariance
├── tests/
│   └── test_invariance.py    # Unit tests for Gauge invariance & π-bound
└── notebooks/
    └── demo_jalon_c.py       # Executable Jalon C demonstration
```

---

## 📜 Citation

If you use **`tuic-m3-core`** in your research, please cite:

```bibtex
@software{tuic_m3_core_2026,
  author       = {TUIC Academic Consortium},
  title        = {tuic-m3-core: Reference Engine for Informational Gauge Theory & M3 CDGA},
  year         = 2026,
  publisher    = {Zenodo}
}
```

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
