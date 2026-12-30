# GMDH research protocol

Primary source: [Ivakhnenko 1971](https://gmdh.net/articles/history/polynomial.pdf).

Prototype: pairwise quadratic least squares, validation-ranked beam, early stopping. This is a simplified reconstruction, not an exact historical reproduction. Evaluate on independent test sets with repeated seeds; compare polynomial ridge, boosted trees and MLP, with equivalent validation budgets. Synthetic polynomial targets are sanity checks, not evidence of general superiority.

Setun comparison: [historical architecture](https://www.computer-museum.ru/english/setun.htm), [modern BitNet kernels](https://arxiv.org/abs/2410.16144). Ternary arithmetic alone is not novel.
