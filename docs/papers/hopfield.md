# Hopfield (1982) / 霍普菲尔德网络

[Original paper / 原文](https://pmc.ncbi.nlm.nih.gov/articles/PMC346238/) · DOI 10.1073/pnas.79.8.2554

## Core idea / 核心思想
EN: Store patterns as attractors of recurrent binary dynamics. Asynchronous updates can recover a pattern from a corrupted cue.
中文：将记忆存为循环二值动力系统的吸引子，通过异步更新从受损线索恢复模式。

## Reconstruction / 复现
We use bipolar states, symmetric Hebbian weights with zero diagonal, and sequential updates with ties unchanged. / 使用双极状态、对称 Hebbian 权重、零对角线和顺序异步更新，零场保持原状态。

W_ij = sum(p_i p_j), i != j; E = -s^T W s / 2.

A single update has energy change −(new−old) times the local field, which is nonpositive. / 单节点更新的能量变化为状态变化量与局部场乘积的负值，因此非正。

## Experiment / 实验
Run `python -m benchmarks.hopfield`. Seed 42, 32 neurons, 1/4/8 patterns, 0/4/8/12 flipped bits, 40 trials per setting. Exact recovery and monotone energy are checked. / 固定种子，32节点，三种记忆负载，四种噪声，分别40次试验。检查精确恢复及能量单调性。

Execution pending; no measured performance claimed. / 尚待执行，不宣称实测性能。

## Modern connection / 现代联系
Modern Hopfield models and attention motivate comparison, but this binary model is not transformer attention. / 现代Hopfield模型与注意力机制值得对比，但本二值模型不等同于Transformer注意力。

[Playground / 交互实验](../hopfield.html)
