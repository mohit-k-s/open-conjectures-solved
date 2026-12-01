# Disproof of Conjecture 1.1 of Zhi-Wei Sun (`arXiv:1312.1166`)

- **Paper:** Zhi-Wei Sun, *On $a^n+bn$ modulo $m$*, [arXiv:1312.1166](https://arxiv.org/abs/1312.1166) (December 2013).
- **Conjecture (Conjecture 1.1):** For any integers $a$ and $m > 0$, the set
  $$\{a^n - n : n = 1, \dots, 2p_m - 3\}$$
  contains a complete system of residues modulo $m$, where $p_m$ denotes the $m$-th prime.
- **Result:** **Refuted.**
- **Minimal Counterexample:** $m = 619$, $a = 184$.
  - The $619$-th prime is $p_{619} = 4567$, so $2p_{619} - 3 = 9131$.
  - As $n$ ranges over $\{1, 2, \dots, 9131\}$, the values $184^n - n \bmod 619$ cover only $618$ of the $619$ residue classes modulo $619$, omitting **$336 \pmod{619}$**.
  - The least positive integer $n$ with $184^n - n \equiv 336 \pmod{619}$ is $n = 9141 > 9131$.
  - A second counterexample is $m = 829$, $a = 525$ ($p_{829} = 6361$, $2p_{829} - 3 = 12719$), which also covers only $828$ of the $829$ residue classes modulo $829$.

## Verification

Run the standalone zero-dependency verification script:

```bash
python3 verify.py
```

See [PROOF.md](PROOF.md) for the self-contained proof.
