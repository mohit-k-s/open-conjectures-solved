# Open Conjectures Solved

A collection of self-contained proofs, refutations, and exact verification scripts for pre-2026 open mathematical conjectures and unanswered research questions (with no known prior public resolution at the time of writing).

## Index

| # | Year | Problem | Source | Verdict | Directory |
|---|------|---------|--------|---------|-----------|
| 1 | 2011 | **Sondow–Nicholson–Noe Ramanujan Prime Conjecture** (Conjecture 5) | [arXiv:1105.2249](https://arxiv.org/abs/1105.2249) / *JIS* 2011 | **Refuted** (at $m=22, n=9 \ge N(22)=2$: $\pi(R_{198}) \ge 448 > 440 = 22\pi(R_9)$) | [`sondow-nicholson-noe-ramanujan-1105.2249`](results/sondow-nicholson-noe-ramanujan-1105.2249/) |
| 2 | 2012 | **Hanusa–Nath Even Monotonicity Conjecture for Self-Conjugate Cores** | [arXiv:1201.6629](https://arxiv.org/abs/1201.6629) / *JNT* 2013 | **Refuted** (at $n=40, 2t=10$: $sc_{12}(40) = 16 = sc_{10}(40)$) | [`hanusa-nath-self-conjugate-cores-1201.6629`](results/hanusa-nath-self-conjugate-cores-1201.6629/) |
| 3 | 2012 | **Zhi-Wei Sun Prime-Power Inequality Conjecture** (Conjecture 2.1) | [arXiv:1208.2683](https://arxiv.org/abs/1208.2683) | **Refuted** (at $n=9$ for all sufficiently small $\alpha > 0$, e.g. $\alpha=1/1000$, via $23\# > (23/e)^9$) | [`sun-prime-power-inequality-1208.2683`](results/sun-prime-power-inequality-1208.2683/) |
| 4 | 2013 | **Zhi-Wei Sun $a^n - n$ Complete Residue System Conjecture** (Conjecture 1.1) | [arXiv:1312.1166](https://arxiv.org/abs/1312.1166) | **Refuted** (at $m=619, a=184$: $\{184^n - n : 1 \le n \le 2p_{619}-3=9131\}$ omits $336 \pmod{619}$) | [`sun-power-minus-n-residues-1312.1166`](results/sun-power-minus-n-residues-1312.1166/) |
| 5 | 2014 | **Worst-Case Solution to a Stochastic Matrix Inequality** ($\mu \ge (1-\epsilon)\mu P$) | [MO 188072](https://mathoverflow.net/questions/188072) / [IIS-L-49108](https://isitsolved.com/longlist/IIS-L-49108) | **Refuted** (Conjecture 1 for all universal constants via expanders) + **Proved** ($\ell_\infty$-mixing bound) | [`stochastic-matrix-inequality-mo188072`](results/stochastic-matrix-inequality-mo188072/) |
| 6 | 2017 | **Splittable $O(n,n)$ Gram Matrices for Positive-Definite Lattices** | [MO 265971](https://mathoverflow.net/questions/265971) / [IIS-L-32186](https://isitsolved.com/longlist/IIS-L-32186) | **Partial** (isoduality obstruction + finite decision procedure + explicit 32D splittable 2-modular lattice of min norm 4; $Q_{32}$ open) | [`splittable-on-lattices-mo265971`](results/splittable-on-lattices-mo265971/) |
| 7 | 2021 | **Racicot–Rosso Knödel Graph Domination Conjecture** (Conjecture 4.1) | [arXiv:2102.00505](https://arxiv.org/abs/2102.00505) / *DMTCS* 2022 | **Refuted** (at $n=22, p=5$: $\gamma(KG_{22}) = 6 > 5 = \lceil 22/5 \rceil$, with 5-line elementary proof; also fails at $n=24, 26$) | [`racicot-rosso-knodel-domination-2102.00505`](results/racicot-rosso-knodel-domination-2102.00505/) |
| 8 | 2021 | **Grytczuk–Kordulewski–Pawlik $P$-Nonchalant Words Conjecture** (Conjecture 6) | [arXiv:2104.04841](https://arxiv.org/abs/2104.04841) / *JIS* 2021 | **Refuted** (for $P = \mathtt{AABBCC}$, $n = \mu(P) = 2$: sequence terminates at length $21$ with extremal word `211211112111112111212`) | [`grytczuk-kordulewski-pawlik-nonchalant-2104.04841`](results/grytczuk-kordulewski-pawlik-nonchalant-2104.04841/) |
| 9 | 2023 | **Grytczuk–Pawlik–Pleszczyński Dihedral Shuffle Square Conjecture** (Conjecture 2) | [arXiv:2308.13882](https://arxiv.org/abs/2308.13882) | **Refuted** (minimal 8-letter counterexample `01100022` + infinite family $W_{2n}$ for all $n \ge 4$) | [`grytczuk-pawlik-pleszczynski-dihedral-2308.13882`](results/grytczuk-pawlik-pleszczynski-dihedral-2308.13882/) |

## Running All Verifications

Every result directory contains `README.md`, `PROOF.md`, and a standalone zero-dependency Python 3 script `verify.py`:

```bash
for f in results/*/verify.py; do
  echo "=== $f ==="
  python3 "$f"
done
```
