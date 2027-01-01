# The memory needed to locate one drifting outlier

**One of n sources repeatedly emits an anomalous qubit.** The ordinary and anomalous states can rotate together between shots. How often can a receiver locate the faulty source without ever accusing a good one?

For orthogonal emissions, k≥1 shots and a retained quantum system of m levels, let M be the smaller of m and n−1. The minimum abstention probability is

```math
\frac{1+2^{k-1}(n-1)+(2^{k-1}-1)(n-1)/M}{n^k}.
```

For two shots and ten ports the unrestricted minimum is 20%. A receiver keeping only classical records must abstain at least 28% of the time. The general formula also handles nonorthogonal emissions. It allows joint operations within each shot.

## How it works

A total-spin measurement keeps information about the outlier while dropping the unknown orientation. The receiver alternates between a classical suspect list and a coherent register containing a regular simplex. Only the latter requires quantum storage.

## Read and reproduce

- [Model and main result](science/result.md)
- [How a single memory boundary constrains every receiver](science/memory.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later and NumPy.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
