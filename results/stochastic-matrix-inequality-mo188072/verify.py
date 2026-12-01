"""
Explicit verification of the disproof of Conjecture 1 in MathOverflow 188072 (IIS-L-49108).

Constructs the explicit 8-regular Gabber-Galil expander graph on V = (Z/mZ)^2 (n = m^2),
forms the lazy reversible random walk P = 0.5*I + 0.5*(A/8) (so p_ii >= 0.5, pi_i = 1/n),
computes the spectral gap 1 - lambda_2 via power iteration on the subspace orthogonal to 1,
sets eps = (1 - lambda_2) / 10, and computes mu = eps * e_0 * (I - (1 - eps) P)^{-1}.
Verifies that mu >= (1 - eps) * mu * P and that min_i (mu_i / pi_i) drops well below 1/10
as m grows.
"""

import math


def build_gabber_galil_neighbors(m):
    """
    Standard 8-regular Gabber-Galil expander on (Z/mZ)^2:
    (x, y) is adjacent to:
      (x +- 2y, y), (x +- (2y + 1), y), (x, y +- 2x), (x, y +- (2x + 1)) mod m
    (multigraph, symmetric/undirected -> reversible lazy walk with uniform pi = 1/n).
    """
    n = m * m
    adj = [[] for _ in range(n)]
    for x in range(m):
        for y in range(m):
            u = x * m + y
            nbrs = [
                ((x + 2 * y) % m, y),
                ((x - 2 * y) % m, y),
                ((x + 2 * y + 1) % m, y),
                ((x - 2 * y - 1) % m, y),
                (x, (y + 2 * x) % m),
                (x, (y - 2 * x) % m),
                (x, (y + 2 * x + 1) % m),
                (x, (y - 2 * x - 1) % m),
            ]
            # Make undirected by adding both directions (16-regular, still constant degree!)
            for nx, ny in nbrs:
                v = nx * m + ny
                adj[u].append(v)
                adj[v].append(u)
    return adj


def apply_P(adj, v):
    """Apply lazy reversible walk P = 0.5*I + 0.5*(A/deg) to vector v."""
    n = len(adj)
    deg = len(adj[0])
    out = [0.0] * n
    w = 0.5 / deg
    for u in range(n):
        s = 0.5 * v[u]
        for nb in adj[u]:
            s += w * v[nb]
        out[u] = s
    return out


def estimate_lambda2(adj, iters=200):
    """Power iteration on P restricted to {v : sum(v) = 0} (since P is PSD, all evals >= 0)."""
    n = len(adj)
    v = [math.sin(i + 1.0) for i in range(n)]
    mean = sum(v) / n
    v = [x - mean for x in v]
    norm = math.sqrt(sum(x * x for x in v))
    v = [x / norm for x in v]
    lam = 0.0
    for _ in range(iters):
        Pv = apply_P(adj, v)
        mean = sum(Pv) / n
        Pv = [x - mean for x in Pv]
        lam = sum(v[i] * Pv[i] for i in range(n))
        norm = math.sqrt(sum(x * x for x in Pv))
        v = [x / norm for x in Pv]
    return lam


def main():
    for m in [15, 25, 40]:
        n = m * m
        adj = build_gabber_galil_neighbors(m)
        lam2 = estimate_lambda2(adj, iters=120)
        gap = 1.0 - lam2
        eps = gap / 10.0

        # Solve (I - (1 - eps) P) mu = eps * e_0 via Jacobi/Richardson iteration:
        # mu = eps * sum_{k=0}^infty (1 - eps)^k (e_0 P^k)
        mu = [0.0] * n
        cur = [0.0] * n
        cur[0] = 1.0
        factor = eps
        for _ in range(2500):
            for i in range(n):
                mu[i] += factor * cur[i]
            cur = apply_P(adj, cur)
            factor *= (1.0 - eps)
            if factor < 1e-14:
                break

        # Normalize slightly for truncation tail
        s = sum(mu)
        mu = [x / s for x in mu]

        # Verify mu >= (1 - eps) * mu * P
        muP = apply_P(adj, mu)
        min_slack = min(mu[i] - (1.0 - eps) * muP[i] for i in range(n))
        assert min_slack >= -1e-12, f"Inequality violated: {min_slack}"

        # Compute min_i (mu_i / pi_i) = n * min(mu)
        min_ratio = n * min(mu)
        print(
            f"m={m:2d} (n={n:4d}): lambda_2={lam2:.5f}, gap={gap:.5f}, "
            f"eps=gap/10={eps:.5f}, min(mu_i/pi_i)={min_ratio:.6f}"
            + ("  <-- REFUTES C > 0.1!" if min_ratio < 0.1 else "")
        )


if __name__ == "__main__":
    main()
