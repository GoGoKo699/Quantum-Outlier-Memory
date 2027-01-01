# Learning guide

## Source bridge

[S. D. Bartlett, T. Rudolph and R. W. Spekkens, Reference frames, superselection rules, and quantum information, arXiv v3 (2007)](https://arxiv.org/pdf/quant-ph/0610030v3)

Sections II.C and III.A.2 explain averaging over rotations and the separation between spin and multiplicity. The multiplicity coordinate here is a direction in the zero-sum label space. Its distribution carries the source identity through arbitrarily different frames.

The first 11 milestones develop the background needed to answer “Which smaller problem captures the receiver?” The last 19 connect the mechanism and its limits to the question “When is the full coherent register indispensable?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | What identifies the anomalous source? | One port has a different pure state but retains its label as the basis changes. [Model](../science/result.md) |
| M02 · M01 | How does the squared overlap enter? | Decompose the anomalous state along the ordinary vector and its orthogonal complement. [Model](../science/result.md) |
| M03 · M02 | What does a common rotation preserve? | All port labels remain fixed while the spin coordinates rotate together. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M04 · M03 | Why can we analyze one excitation? | In the ordinary basis the nontrivial component has one exceptional excitation at the faulty label. [Model](../science/result.md) |
| M05 · M04 | Which component erases the label? | Project a standard basis vector onto the uniform direction and obtain squared norm one over n. [Model](../science/result.md) |
| M06 · M05 | What is left after projection? | Normalize the zero-sum remainder to obtain vertices of a regular simplex. [Model](../science/result.md) |
| M07 · M06 | What does a multiplicity register retain? | Separate repeated copies of the same spin representation from the rotating spin coordinate. [Source](https://arxiv.org/pdf/quant-ph/0610030v3) |
| M08 · M07 | How does abstention differ from a guess? | An incorrect label is forbidden even on a branch of arbitrarily small probability. [Context](../references/README.md) |
| M09 · M08 | Why count quantum dimension at a boundary? | All output records may survive classically but the coherent part must fit before the next shot. [Model](../science/result.md) |
| M10 · M09 | What do Haar-random rotations reveal? | They eliminate correlations between inequivalent spin sectors and wash out the common orientation. [Model](../science/result.md) |
| M11 · M10 | Which smaller problem captures the receiver? | The useful shots leave copies of a labeled simplex vector and the other shots carry no label information. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M12 · M11 | How often does a useful shot arrive? | Multiply the orthogonal weight by the nonsymmetric fraction of a single excitation. [Model](../science/result.md) |
| M13 · M12 | Why can useful shots be counted independently? | The product structure and invariant sector probabilities make the flags independent across shots. [Model](../science/result.md) |
| M14 · M13 | How can the first useful shot shrink the label set? | Project onto zero-sum vectors supported on a subset of size M plus one. [Model](../science/result.md) |
| M15 · M14 | Why do the subset effects sum correctly? | Permutation symmetry forces their sum to be scalar on the standard space and trace fixes the scalar. [Check](../verification/README.md) |
| M16 · M15 | What does a subset outcome exclude? | Every candidate outside the subset has zero probability for that record. [Model](../science/result.md) |
| M17 · M16 | Which information is stored coherently? | The normalized surviving vectors form another simplex inside M dimensions. [Model](../science/result.md) |
| M18 · M17 | How do Gram matrices certify an instrument? | Split the matrix into orthogonal successful labels and a positive failure matrix with the remaining overlaps. [Model](../science/result.md) |
| M19 · M18 | What happens at the second useful shot? | Two negative overlaps multiply to a positive number and permit a rank-one failure matrix. [Model](../science/result.md) |
| M20 · M19 | Why does the next failure need memory again? | The restricted input family has negative overlaps so subtracting its common success leaves a simplex. [Check](../verification/README.md) |
| M21 · M20 | How is the protocol independent of its end time? | Keep the parity of informative flags and act on the current residual without knowing future frames. [Model](../science/result.md) |
| M22 · M21 | Why allow the receiver to know every flag in the converse? | The enlarged receiver only makes the resulting lower bound stronger in scope. [Model](../science/result.md) |
| M23 · M22 | What limits odd numbers of useful shots? | Test the residual positive matrix in the uniform direction to bound average failure. [Proof](../science/memory.md) |
| M24 · M23 | Why refine the first instrument? | Its pure branch vectors preserve a zero sum and have a Gram rank at most M. [Proof](../science/memory.md) |
| M25 · M24 | How do the later copies change the Gram matrix? | For even total count their common off-diagonal multiplier is negative. [Proof](../science/memory.md) |
| M26 · M25 | How are unequal posterior weights handled? | Normalize the diagonal slack to obtain a contraction that kills a known vector. [Proof](../science/memory.md) |
| M27 · M26 | What does the null vector force? | Each diagonal of the contraction is at most one minus its corresponding normalized weight. [Proof](../science/memory.md) |
| M28 · M27 | How does memory enter the inequality? | Combine convexity of the odds ratio with the trace bound of a rank-M contraction. [Proof](../science/memory.md) |
| M29 · M28 | How is the fixed-shot result recovered? | Sum unnormalized failures over branches, then average the conditional values over useful-shot counts. [Proof](../science/memory.md) |
| M30 · M29 | When is the full coherent register indispensable? | A positive probability of an even informative count detects every reduction below n minus one levels. [Model](../science/result.md) |

[Overview](../README.md) · [Scientific context](../references/README.md)
