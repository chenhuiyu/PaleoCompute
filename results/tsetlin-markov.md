# Exact stationary reward

Locally executed NumPy linear solve, symmetric two-state Markov environment, reward probabilities .8/.2. Depth is states per action. Environment switches after each reward with probability q. This is a numerical reconstruction of a historical result, not a novel theorem or Monte Carlo estimate.

| q | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| .001 | .679640 | .763278 | .794014 | .792437 | .785022 | .771250 |
| .01 | .676400 | .750842 | .764210 | .737476 | .695394 | .644260 |
| .05 | .662000 | .703303 | .675813 | .623063 | .576546 | .543591 |
| .1 | .644000 | .657282 | .615828 | .570635 | .539575 | .521057 |

The best sampled depth decreases as switching accelerates. Oracle reward .8. No modern baseline tested. Related variable-depth work: https://www.nature.com/articles/s41598-026-43271-8
Reproduce: python -m benchmarks.tsetlin_markov
