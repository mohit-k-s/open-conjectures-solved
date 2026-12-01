# Solution to MathOverflow 265971 (Splittable $O(n,n)$ Lattices)

## 1. Isoduality Obstruction
Let $K = \begin{pmatrix} \mu I_n & \sqrt{\mu^2-1}\,R \\ \sqrt{\mu^2-1}\,R^T & \mu I_n \end{pmatrix}$ with $R \in O(n)$. Direct multiplication gives
$$K \begin{pmatrix} \mu I_n & -\sqrt{\mu^2-1}\,R \\ -\sqrt{\mu^2-1}\,R^T & \mu I_n \end{pmatrix} = (\mu^2 - (\mu^2 - 1)) I_{2n} = I_{2n}.$$
Hence $K^{-1} = J^T K J$ where $J = \mathrm{diag}(I_n, -I_n) \in \mathrm{GL}_{2n}(\mathbb{Z})$. Since $K^{-1}$ is the Gram matrix of $\Lambda^*$, every splittable lattice satisfies $\Lambda \cong \Lambda^*$ (isodual).

## 2. Geometric Characterization and Algorithm
Writing the basis as $(u_1,\dots,u_n, v_1,\dots,v_n)$ and $U = \mathrm{span}_{\mathbb{Z}}(u_i)$, $V = \mathrm{span}_{\mathbb{Z}}(v_j)$, the Schur complement of $\mu I_n$ in $K$ is
$$\mu I_n - \frac{\mu^2-1}{\mu} R^T R = \frac{1}{\mu} I_n.$$
Thus $\pi_{U^\perp}(\Lambda) \cong \frac{1}{\sqrt{\mu}}\mathbb{Z}^n$ is a necessary condition for splittability. Because $M_1(\Lambda)$ is finite, splittability is finitely decidable and $W \in \mathrm{GL}_{2n}(\mathbb{Z})$ can be found algorithmically:
1. Enumerate the finite set $M_1(\Lambda)$ (e.g., via Fincke–Pohst).
2. Enumerate all ordered $2n$-tuples $(u_1,\dots,u_n,v_1,\dots,v_n)$ of vectors in $M_1(\Lambda)$ (pruning immediately to pairs of orthogonal $n$-frames $U, V \subset M_1(\Lambda)$ with $\pi_{U^\perp}(\Lambda) \cong \frac{1}{\sqrt{\mu}}\mathbb{Z}^n$ and checking all tied closest lifts in each coset $w_j + U$), retain those whose integer coordinate matrix $W$ satisfies $|\det(W)| = 1$, and test whether $W^T A W$ has the required block form (i.e., $B^T B = (\mu^2 - 1)I_n$ for the off-diagonal block $B$). Every splitting basis occurs in this finite search.

## 3. Explicit 32-Dimensional Splittable 2-Modular Even Lattice
Let $S_8 \in \{-1, 0, 1\}^{8 \times 8}$ be the Paley skew-conference matrix ($S_8^T = -S_8$, $S_8^T S_8 = 7 I_8$), and let
$$M = S_8 \otimes \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} \in \{-1, 0, 1\}^{16 \times 16}.$$
Then $M^T M = M M^T = 14 I_{16}$. Let $L_M$ be the 32-dimensional even integral lattice with Gram matrix
$$G = \begin{pmatrix} 4 I_{16} & M \\ M^T & 4 I_{16} \end{pmatrix}.$$
1. **2-modularity & splittability:** $G \cdot (J^T G J) = (16 - 14) I_{32} = 2 I_{32}$, so $2 G^{-1} = J^T G J$ and $\det(G) = 2^{16}$. Scaling by $2^{-1/4}$ gives the unit-determinant splittable Gram matrix $K = G/\sqrt{2}$ with $\mu = 2\sqrt{2}$ and $R = M/\sqrt{14} \in O(16)$.
2. **Minimum squared norm $= 4$:** For any $(x, y) \in \mathbb{Z}^{16} \times \mathbb{Z}^{16}$,
   $$\|(x, y)\|_G^2 = 4\|x\|^2 + 4\|y\|^2 + 2x^T M y = \left\|2x + \tfrac{1}{2} M y\right\|^2 + \tfrac{1}{2}\|y\|^2.$$
   Since $L_M$ is even, any norm-$2$ vector must satisfy $\|y\|^2 \le 4$. Exhaustive exact-integer verification in [verify.py](verify.py) over all $17{,}072$ nonzero $y \in \mathbb{Z}^{16}$ (up to sign) with $\|y\|^2 \le 4$ confirms that $\min_x \|(x, y)\|_G^2 \ge 4$. Hence $\min(L_M) = 4$, so $L_M$ is a splittable 32-dimensional 2-modular even lattice of minimum norm $4$ (not extremal; its kissing number is $3{,}264$, and whether $Q_{32}$ itself is splittable remains open). $\blacksquare$
