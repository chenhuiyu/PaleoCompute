<p align="center"><img src="assets/banner.svg" alt="PaleoCompute — computational archaeology laboratory" width="100%"></p>

<p align="center">
<a href="https://github.com/chenhuiyu/PaleoCompute/actions/workflows/research.yml"><img src="https://github.com/chenhuiyu/PaleoCompute/actions/workflows/research.yml/badge.svg" alt="Research CI"></a>
<img src="https://img.shields.io/badge/license-MIT-c6a66b" alt="MIT">
<img src="https://img.shields.io/badge/research-open-397c70" alt="Open research">
<img src="https://img.shields.io/badge/Python-3.10%2B-397c70" alt="Python">
</p>

<p align="center"><a href="#excavation-atlas">Explore the atlas</a> · <a href="#laboratory">Enter the lab</a> · <a href="#quick-start">Reproduce</a> · <a href="docs/excavation-backlog.md">Research backlog</a></p>

## Interactive museum

The [museum website source](docs/index.html) integrates Atlas, Lab, Playground and Archive. It includes a live browser-based stationary reward solver and an interactive learning automaton. GitHub Pages deployment is configured; check [deployment status](https://github.com/chenhuiyu/PaleoCompute/actions/workflows/pages.yml) before using the expected site URL.

## The forgotten future

What if yesterday's computational constraints concealed tomorrow's algorithms?

PaleoCompute is an open laboratory for computational archaeology. We excavate historical ideas across languages and countries, reconstruct their mathematics, and test them against modern workloads. Negative results are exhibits, too.

## Excavation atlas

![Historical timeline](assets/timeline.svg)

| Era | Exhibit | Origin | Research status |
|:---|:---|:---|:---|
| 1958 | Setun balanced ternary | USSR | Literature lead |
| 1961 | [Tsetlin automata](docs/003-tsetlin.md) | USSR | Prototype + numerical solver |
| 1960s–70s | [GMDH](docs/002-gmdh.md) | USSR | Prototype |
| 1988 | [Sparse Distributed Memory](docs/001-sdm.md) | USA | Prototype + benchmark |
| 1990s | Holographic reduced representations | Global | Candidate |

See the [full excavation backlog](docs/excavation-backlog.md).

## Bilingual paper exhibits / 中英双语论文展品

| Exhibit / 展品 | Paper notes / 论文档案 |
|---|---|
| Setun | [EN + 中文](docs/papers/setun.md) |
| GMDH | [EN + 中文](docs/papers/gmdh.md) |
| SDM | [EN + 中文](docs/papers/sdm.md) |
| Tsetlin | [EN + 中文](docs/papers/tsetlin.md) |

[Interactive playgrounds / 交互实验源码](docs/playgrounds.html) (open as HTML locally or via configured Pages).

## Laboratory

![Research exhibits](assets/exhibits.svg)

### Exhibit 003 · Learning with finite memory

A two-action automaton learns by moving through a finite chain of states.

![tsetlin-flow](assets/tsetlin-flow.svg)

**Question:** Does greater memory depth always improve adaptation? The [stationary Markov solver](benchmarks/tsetlin_markov.py) investigates this under changing reward distributions. [Experiment notes](results/tsetlin-markov.md) contain recorded values; independently reproduce before relying on them.

### Exhibit 002 · Self-organizing polynomial networks

![GMDH structure selection](assets/gmdh-flow.svg)

[GMDH](paleocompute/gmdh.py) builds candidate quadratic units and selects layers using held-out validation. A simplified reconstruction, not a claim of modern superiority.

### Exhibit 001 · Distributed associative memory

![sdm-flow](assets/sdm-flow.svg)

[Implementation](paleocompute/sdm.py) · [Noise benchmark](benchmarks/noise.py) · [Research protocol](docs/001-sdm.md)

## Quick start

```bash
git clone https://github.com/chenhuiyu/PaleoCompute.git
cd PaleoCompute
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m benchmarks.noise
python -m benchmarks.tsetlin_markov
```

## From archive to evidence

![research-flow](assets/research-flow.svg)

| Atlas | Lab | Agent |
|---|---|---|
| Primary sources and historical context | Reproducible experiments and matched baselines | Planned source-grounded research automation |

Research CI is configured for daily runs and code changes. Check [Actions](https://github.com/chenhuiyu/PaleoCompute/actions) for actual run status.

## Research principles

Distinguish historical evidence from hypotheses. Publish seeds, configurations and negative results. Compare matched resources. Never mistake a synthetic experiment for real-world superiority.

<p align="center"><sub>Built for curious minds · MIT License</sub></p>

---

[Project map · 项目地图](https://github.com/chenhuiyu/chenhuiyu.github.io#项目地图--project-map) · [Visualize PyTorch](https://github.com/chenhuiyu/tensorcinema) · [Build an agent](https://github.com/chenhuiyu/agent-engineering-from-scratch)
