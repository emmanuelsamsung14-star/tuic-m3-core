# Formal Mathematical Specification of M3 CDGA

## 1. Morphism Chains and Non-Functorial Transports

Let $(E_a)_{a \in I}$ be a family of vector spaces over a base manifold or cellular complex.
Transports $\tau_{ab} : E_a \to E_b$ are local morphisms, not assumed functorial.

The curvature tensor $\Omega \in C^2$ is defined algebraically by:
$$\Omega_{abc} = \tau_{bc} \tau_{ab} - \tau_{ac} \in \mathrm{Hom}(E_a, E_c)$$

## 2. Combinatorial Coboundary $\delta_n$

The coboundary operator $\delta_n : C^n \to C^{n+1}$ operates on typed chain cochains:
$$(\delta_n \chi)_{a_1 \dots a_{n+1}} = \tau_{a_n a_{n+1}} \chi_{a_1 \dots a_n} + \sum_{k=2}^{n} (-1)^{k-1} \chi_{a_1 \dots \hat{a}_k \dots a_{n+1}} + (-1)^n \chi_{a_2 \dots a_{n+1}} \tau_{a_1 a_2}$$

## 3. Curvature Insertion & Bianchi Identity

- **Algebraic Bianchi Identity**: $\delta_2 \Omega = 0 \in \mathrm{Hom}(E_a, E_d)$
- **Curvature Insertion Operator**:
  $$(\mathcal{K}_\Omega^{(n)} \chi)_{a_1 \dots a_{n+2}} = \Omega_{a_n a_{n+1} a_{n+2}} \circ \chi_{a_1 \dots a_n} - \chi_{a_3 \dots a_{n+2}} \circ \Omega_{a_1 a_2 a_3}$$
- **Curved Coboundary Defect**: $\delta_{n+1}\delta_n \chi = \mathcal{K}_\Omega^{(n)} \chi = [\Omega, \chi]_\smile$

## 4. Maurer-Cartan Equation & Flatness Deformation

For a gauge deformation $A \in C^1$, the twisted coboundary $\delta_A \chi = \delta \chi + [A, \chi]_\smile$ is strictly nilpotent ($\delta_A^2 = 0$) if and only if $A$ solves the Curved Maurer-Cartan equation:
$$\delta_1 A + A \smile A + \Omega = 0$$
