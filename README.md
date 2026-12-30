<h1 align="center">🦴 PaleoCompute</h1>
<p align="center"><b>Old algorithms. New machines. New discoveries.</b></p>
<p align="center">An open laboratory for computational archaeology.</p>

![License](https://img.shields.io/badge/license-MIT-blue)
![Status](https://img.shields.io/badge/status-early%20research-orange)

## Mission

Reviving forgotten algorithms with modern computing. We revisit historical computational ideas, reconstruct their mechanisms, and test whether modern hardware or workloads change their trade-offs. Negative results are welcome.

## Excavation atlas

| Era | Algorithm | Status |
|---|---|---|
| 1988 | Sparse Distributed Memory | Reference implementation |
| 1982 | Hopfield networks | Planned |
| 1990s | Holographic reduced representations | Planned |
| 1970s | Adaptive resonance theory | Planned |

## Excavation 001: Sparse Distributed Memory

Can a distributed associative memory from 1988 offer useful trade-offs for modern memory workloads?

```mermaid
flowchart LR
 A[Binary query] --> B[Hamming radius]
 B --> C[Active hard locations]
 C --> D[Sum signed counters]
 D --> E[Reconstructed value]
```

Read the [historical sources and experiment protocol](docs/001-sdm.md).

## Quick start

```bash
git clone https://github.com/chenhuiyu/PaleoCompute.git
cd PaleoCompute
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m benchmarks.noise
```

The first experiment compares synthetic binary recall against exact nearest-neighbor retrieval over three seeds. No performance or agent-memory superiority is claimed. Results have not yet been verified.

## Roadmap

- Atlas: historical sources, assumptions, and mathematical reconstructions.
- Lab: reproducible benchmarks, resource-matched comparisons, CPU/GPU kernels.
- Agent: source-grounded discovery of historical constraints and testable hypotheses.

## Research principles

Separate historical evidence from hypotheses. Publish configurations, seeds, code, and negative results. Never equate synthetic recall with real-world agent performance.

MIT license.
