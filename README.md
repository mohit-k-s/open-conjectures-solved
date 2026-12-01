# Open Conjectures Solved

A collection of self-contained proofs, refutations, and exact verification scripts for pre-2026 open mathematical conjectures and unanswered research questions (with no known prior public resolution at the time of writing).

## Index

| # | Year | Problem | Source | Verdict | Directory |
|---|------|---------|--------|---------|-----------|
| 1 | 2011 | **Sondow–Nicholson–Noe Ramanujan Prime Conjecture** (Conjecture 5) | [arXiv:1105.2249](https://arxiv.org/abs/1105.2249) / *JIS* 2011 | **Refuted** (at $m=22, n=9 \ge N(22)=2$: $\pi(R_{198}) \ge 448 > 440 = 22\pi(R_9)$) | [`sondow-nicholson-noe-ramanujan-1105.2249`](results/sondow-nicholson-noe-ramanujan-1105.2249/) |
| 2 | 2012 | **Zhi-Wei Sun Prime-Power Inequality Conjecture** (Conjecture 2.1) | [arXiv:1208.2683](https://arxiv.org/abs/1208.2683) | **Refuted** (at $n=9$ for all sufficiently small $\alpha > 0$, e.g. $\alpha=1/1000$, via $23\# > (23/e)^9$) | [`sun-prime-power-inequality-1208.2683`](results/sun-prime-power-inequality-1208.2683/) |
| 3 | 2023 | **Grytczuk–Pawlik–Pleszczyński Dihedral Shuffle Square Conjecture** (Conjecture 2) | [arXiv:2308.13882](https://arxiv.org/abs/2308.13882) | **Refuted** (minimal 8-letter counterexample `01100022` + infinite family $W_{2n}$ for all $n \ge 4$) | [`grytczuk-pawlik-pleszczynski-dihedral-2308.13882`](results/grytczuk-pawlik-pleszczynski-dihedral-2308.13882/) |
| 4 | 2014 | **Worst-Case Solution to a Stochastic Matrix Inequality** ($\mu \ge (1-\epsilon)\mu P$) | [MO 188072](https://mathoverflow.net/questions/188072) / [IIS-L-49108](https://isitsolved.com/longlist/IIS-L-49108) | **Refuted** (Conjecture 1 for all universal constants via expanders) + **Proved** ($\ell_\infty$-mixing bound) | [`stochastic-matrix-inequality-mo188072`](results/stochastic-matrix-inequality-mo188072/) |
| 5 | 2017 | **Splittable $O(n,n)$ Gram Matrices for Positive-Definite Lattices** | [MO 265971](https://mathoverflow.net/questions/265971) / [IIS-L-32186](https://isitsolved.com/longlist/IIS-L-32186) | **Partial** (isoduality obstruction + finite decision procedure + explicit 32D splittable 2-modular lattice of min norm 4; $Q_{32}$ open) | [`splittable-on-lattices-mo265971`](results/splittable-on-lattices-mo265971/) |

## Running All Verifications

Every result directory contains `README.md`, `PROOF.md`, and a standalone zero-dependency Python 3 script `verify.py`:

```bash
for f in results/*/verify.py; do
  echo "=== $f ==="
  python3 "$f"
done
```
