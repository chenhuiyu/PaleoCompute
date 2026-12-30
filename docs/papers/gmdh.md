# GMDH / 自组织多项式网络

## Original source / 原始文献
[Ivakhnenko, Polynomial Theory of Complex Systems (1971)](https://gmdh.net/articles/history/polynomial.pdf)

## Core idea and context / 核心思想与背景
**EN:** Fit quadratic units on pairs of features, rank by independent validation error and retain candidates for the next layer.

**中文：** 对特征两两组合拟合二阶多项式，以独立验证误差排序，保留候选节点构建下一层。

## Reconstruction / 复现方法
**EN:** Python prototype uses least squares, a fixed beam and early stopping; playground illustrates one polynomial unit, not full training.

**中文：** Python 原型采用最小二乘、固定候选宽度及早停；交互实验展示单个多项式节点，不是完整训练。

## Modern connections and research hypothesis / 现代联系与研究假设
**EN:** Compare small-data regression against polynomial ridge, boosted trees and MLP under matched validation budgets.

**中文：** 在相同验证预算下，与多项式岭回归、提升树及 MLP 比较小样本回归。

## Evidence / 实验证据
No new validated comparative results in this exhibit. / 本展品尚无新增经验证的对比实验结果。

[Interactive playground / 交互实验](../playgrounds.html#gmdh)
