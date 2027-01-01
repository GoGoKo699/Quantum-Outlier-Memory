# How a single memory boundary constrains every receiver

[Overview](../README.md) · [Model and theorem](result.md) · [How a single memory boundary constrains every receiver](memory.md) · [Sources](../references/README.md)

## The memory converse

For odd t all t copies have off-diagonal Gram entries −(n−1)^(−t). Test the positive residual on the all-ones vector. Average failure is at least (n−1)^(1−t), even for a joint receiver. For even t≥2 expose every Kraus label after processing the first informative shot. Pure-branch output vectors aᵢ for location i occupy dimension at most M on their span and satisfy Σ_i aᵢ=0. Earlier symmetric shots are label independent and may be purified by exposing a classical mixture for this bound. Already successful labels can just be stored. Let G be the unnormalized Gram matrix of these aᵢ.

Allow unrestricted joint processing of this branch with all remaining copies. Their off-diagonal overlap is −r, with r=(n−1)^(1−t). If fᵢ is the unnormalized probability of failure on this branch, positivity of the residual implies

```math
D-G\succeq0,\qquad D_{ii}=G_{ii}+f_i/r,
```

with D diagonal. Delete zero coordinates and ignore a zero branch. Write H=D^(−1/2) G D^(−1/2) and pᵢ=Dᵢᵢ/Tr D. This contraction has rank at most M and annihilates the vector with components √pᵢ. Hence 0≤hᵢ=Hᵢᵢ≤1−pᵢ. Convexity of x/(1−x) gives, for u=Σ pᵢ hᵢ,

```math
\frac{u}{1-u}\le\sum_i\frac{p_i h_i}{1-h_i}\le\sum_i h_i\le M.
```

Since u=Tr G/Tr D, we obtain Σ fᵢ≥r Tr G/M. Summing all refined branches and dividing by n proves the even case. No assumption of equal posterior probabilities enters this argument. Averaging over sector flags proves the converse under worst-case frames because the receiver constructed above succeeds uniformly.

[Reproduction and finite checks](../verification/README.md)
