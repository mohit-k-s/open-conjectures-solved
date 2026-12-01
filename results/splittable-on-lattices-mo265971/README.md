# Splittable $O(n,n)$ Gram Matrices for Positive-Definite Lattices (MO 265971)

**Status:** Partial solution (structural characterization + algorithm + explicit 32D splittable 2-modular even lattice of minimum norm 4; whether $Q_{32}$ itself is splittable remains open)  
**Source:** C. Murthy, [MathOverflow 265971](https://mathoverflow.net/questions/265971) (2017) / [isitsolved.com IIS-L-32186](https://isitsolved.com/longlist/IIS-L-32186)

## Summary
A unimodular $2n$-dimensional lattice $\Lambda$ of minimum squared norm $\mu$ is *splittable* if it has a $\mathbb{Z}$-basis of minimal vectors with Gram matrix
$$K = \begin{pmatrix} \mu I_n & \sqrt{\mu^2-1}\,R \\ \sqrt{\mu^2-1}\,R^T & \mu I_n \end{pmatrix}, \qquad R \in O(n).$$

We prove:
1. **Isoduality obstruction:** $K^{-1} = J^T K J$ with $J = \mathrm{diag}(I_n, -I_n) \in \mathrm{GL}_{2n}(\mathbb{Z})$, so every splittable lattice is isodual ($\Lambda \cong \Lambda^*$).
2. **Algorithm:** A necessary condition for splittability is the existence of an orthogonal $n$-frame $U \subset M_1(\Lambda)$ whose orthogonal projection $\pi_{U^\perp}(\Lambda)$ is isometric to $\frac{1}{\sqrt{\mu}}\mathbb{Z}^n$; lifting its orthogonal basis via $O(n)$ cubic-lattice rounding in $U$ and checking whether the lifts form an orthogonal $n$-frame of minimal vectors gives a finite algorithm to decide splittability and construct $W \in \mathrm{GL}_{2n}(\mathbb{Z})$.
3. **Explicit 32D splittable 2-modular lattice:** Using the weighing matrix $M = S_8 \otimes H_2 \in W(16, 14)$, the Gram matrix $G = \begin{pmatrix} 4I_{16} & M \\ M^T & 4I_{16} \end{pmatrix}$ defines an explicit **32-dimensional 2-modular even lattice** ($\min = 4, \det = 2^{16}$, kissing number $3{,}264$) whose determinant-1 scaling is splittable. Whether Quebbemann's $Q_{32}$ itself is splittable remains open.

## Files
- [PROOF.md](PROOF.md) — Complete proof and construction.
- [verify.py](verify.py) — Exact integer verification that $M^T M = 14 I_{16}$ and that $L_M$ has zero vectors of norm $2$.
