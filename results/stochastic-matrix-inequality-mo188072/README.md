# Worst-Case Solution to a Stochastic Matrix Inequality (MO 188072)

**Status:** Conjecture 1 **Refuted** (for all universal constants); $\ell_\infty$-mixing version of Conjecture 2 **Proved**  
**Source:** M. Burtke, [MathOverflow 188072](https://mathoverflow.net/questions/188072) (2014) / [isitsolved.com IIS-L-49108](https://isitsolved.com/longlist/IIS-L-49108)

## Summary
Let $P$ be a reversible $n \times n$ stochastic matrix with stationary distribution $\pi$, $p_{ii} \ge \frac{1}{2}$, and eigenvalues $1 = \lambda_1 > \lambda_2 \ge \dots \ge \lambda_n \ge 0$. Suppose a probability distribution $\mu$ satisfies $\mu \ge (1 - \epsilon)\mu P$.

- **Conjecture 1** asks whether $\epsilon < c(1 - \lambda_2)$ implies $\mu_i \ge C\pi_i$ for universal constants $c, C > 0$ (e.g., $c = C = 1/10$).
  We **refute** this for *every* choice of universal constants $c, C > 0$ using any family of bounded-degree expander graphs (e.g., explicit Gabber–Galil expanders on $(\mathbb{Z}/m\mathbb{Z})^2$), where $\min_i (\mu_i/\pi_i) = O(n^{-\alpha}) \to 0$.
- **Conjecture 2 ($\ell_\infty$ mixing time):** We prove in 3 lines that $\mu_i \ge \frac{1}{2}(1 - \epsilon)^{\tau_{\mathrm{mix}}^\infty(1/2)} \pi_i$ for all $i$.

## Files
- [PROOF.md](PROOF.md) — Complete proof and disproof.
- [verify.py](verify.py) — Explicit numerical verification on Gabber–Galil expanders ($n = 225, 625, 1600$).
