# Excavation backlog

Research hypotheses, not novelty or superiority claims.

| Candidate | Historical origin | Modern experiment | Baseline | Evidence status |
|---|---|---|---|---|
| Balanced ternary / Setun | USSR, 1958 | Packed ternary matrix multiplication and quantization error | int8, binary, modern ternary kernels | Historical sources below |
| GMDH | Soviet Ukraine, late 1960s | Validation-selected polynomial networks for small tabular datasets | polynomial ridge, gradient boosting, MLP | Historical source below |
| Tsetlin learning automata | USSR, 1960s | Online adaptation under distribution shift | bandits, online classifiers, modern Tsetlin machines | Source review pending |
| Zhuravlev recognition algorithms | USSR | Structured voting over feature subsets | nearest neighbors, trees | Source review pending |
| Kantorovich optimization | USSR, 1939 | Historical resource allocation formulations vs modern solvers | HiGHS | Source review pending |
| Kolmogorov-Arnold representation | USSR, 1950s | Compare modern KAN variants and MLPs at matched budgets | MLP | Active modern research; source review pending |
| Ivakhnenko-style self-organizing models | USSR | Architecture growth with held-out selection | fixed-depth models | See GMDH |
| Sparse distributed memory | USA, 1988 | Capacity, noise, memory budget | exact nearest neighbor | Prototype available |
| Holographic reduced representations | 1990s | Compositional memory under interference | explicit key-value storage | Source review pending |
| Reservoir computing | 2000s | Low-data temporal prediction | linear autoregression, GRU | Source review pending |

## Verified historical reading leads

- Brusentsov and Alvarez, [Ternary Computers: The Setun and the Setun 70](https://opendl.ifip-tc6.org/db/conf/ifip9/sorucom2006/BrusentsovA06.pdf).
- [The order code and an interpretative system for the Setun computer](https://doi.org/10.1016/0041-5553(63)90153-8).
- [Self-Organization GMDH Computer Aided Design for Modelling of Cyclic Processes](https://doi.org/10.1016/S1474-6670(17)61743-9).

## Admission criteria

Before implementing: locate primary sources, identify historical constraints, survey modern descendants, specify a falsifiable hypothesis and matched baselines. Publish negative results. Never assume that historical obscurity implies novelty.
