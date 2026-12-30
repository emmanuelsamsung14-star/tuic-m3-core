"""Executable Demonstration Script for Milestone C (Jalon C)."""
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../src")))

from m3_engine.toric_complex import ToricComplexU1
from m3_engine.riemannian import minimize_face_energy

def main():
    print("=" * 60)
    print(" TUIC / M3 Engine - Demonstration of Milestone C (Jalon C)")
    print("=" * 60)

    torus = ToricComplexU1(size=3, seed=100)
    e_start = torus.compute_face_energy()
    wx_start, wy_start = torus.compute_cycle_holonomies()

    print(f"[Init] Torus T^2_3 Face Energy E_face = {e_start:.6f}")
    print(f"[Init] Non-contractible Holonomies W(gamma_x) = {wx_start:.4f}, W(gamma_y) = {wy_start:.4f}")

    print("\n[Executing Riemannian Gradient Descent (200 steps)]...")
    history = minimize_face_energy(torus, steps=200, lr=0.08)

    e_end = torus.compute_face_energy()
    wx_end, wy_end = torus.compute_cycle_holonomies()

    print(f"\n[Final] Torus T^2_3 Face Energy E_face = {e_end:.6e}")
    print(f"[Final] Non-contractible Holonomies W(gamma_x) = {wx_end:.4f}, W(gamma_y) = {wy_end:.4f}")
    print("=" * 60)

if __name__ == "__main__":
    main()
