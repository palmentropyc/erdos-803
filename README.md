# Erdős Problem 803: the density of D-balanced subgraphs as a function of D

Erdős and Simonovits asked in 1970 whether every graph with n vertices and at least n log n edges contains an O(1)-balanced subgraph with m vertices and at least εm log m edges (D-balanced: maximum degree at most D times the minimum degree). Noga Alon answered no in 2008.

Here: which density can be guaranteed when D may grow with n. For graphs with n log n edges the order is √(log n/log log n) for all D from 1 to 2^((log n)^(1/2 − ε)), and log D for all D from 2^√(log n) to n. The same is done for n(log n)^a edges, a > 0. Known before: the order for bounded D (from the paper of Chakraborti, Janzer, Methuku and Montgomery, which also has the lower bound in the first range), the order up to a factor √(log log n) for the other D of the first range, and the upper bound log D for a = 1 (Alon). New: that factor is removed, by a later start of the geometric progression of set sizes of Chakraborti et al.; and the lower bound log D, with tools of Janzer and Sudakov.

- `PROOF.md` – statements and proofs (by hand).
- `check_constants.py` – the main inequalities between constants with the real parameters, the count of the middle levels, and Lemma 1 with exact binomial coefficients; with controls.
- `check_graphs.py` – Lemma 1 on random graphs against dense subgraphs, the two counting inequalities on four balanced subgraphs, and the procedure of Theorem 2 run to the end on 30 cases with an independent test of the output; with controls.
- `run_all.sh` – runs everything (Python 3 without other packages; about half a minute). Output in `logs/`.

## Use of AI
Claude Opus 5.6 in Claude Code wrote the proof, the code and the text at the request of Daniel Seijo. No human mathematician has checked it.
