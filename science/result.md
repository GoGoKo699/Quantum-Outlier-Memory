# The memory needed to locate one drifting outlier

At each of k shots, n labeled sources each emit one pure qubit. An unknown but fixed port j emits a different qubit from all the rest. The ordinary and anomalous states have squared overlap q. Their common orientation can change arbitrarily between shots. The inputs are products conditional on these choices. Within a shot the receiver may process all qubits jointly. Between shots it keeps a quantum system of dimension at most m and unlimited classical information. There is no correlated external memory. It may identify j or abstain, and must never report a wrong location. Assume n≥2 and set M=min(m,n−1). The guarantee is worst case over labels and orientations.

Let T be binomial with k trials and probability p=(1−q)(n−1)/n. The smallest possible abstention probability is E F(T), where

```math
F(0)=1,\qquad F(t)=\begin{cases}(n-1)^{1-t} & t\text{ odd},\\ (n-1)^{1-t}/M & t\text{ positive even}.\end{cases}
```

The same procedure works without knowing q. Different overlaps per shot give a sum of independent Bernoulli indicators with the corresponding probabilities. For orthogonal emissions and k≥1 the answer reduces to

```math
\frac{1+2^{k-1}(n-1)+(2^{k-1}-1)(n-1)/M}{n^k}.
```

For two shots with orthogonal emissions and n≥3, unlimited coherent memory achieves abstention 2/n. Classical memory alone achieves (3n−2)/n². For general overlaps, a register of n−1 levels is necessary to attain the unrestricted optimum if any positive even T has positive probability.

## Extracting an informative shot

Work first in the basis of the ordinary and orthogonal states. The exceptional qubit is a superposition with squared amplitudes q and 1−q. The all-ordinary component is symmetric. The one-excitation coordinate vector e_j has squared projection 1/n on the symmetric subspace. Its normalized remainder is

```math
v_j=\sqrt{\frac{n}{n-1}}\left(e_j-\frac{\mathbf{1}}n\right),
```

where 1 denotes the all-ones vector. The v_j sum to zero and distinct vectors have inner product −1/(n−1). This one-excitation remainder is the highest-weight space of the spin n/2−1 representation, with multiplicity n−1. Indeed collective excitation removal sends every e_j to the same vacuum. The orthogonal complement of the symmetric vector is its kernel in that sector. Each highest-weight vector generates its own equivalent spin ladder by collective lowering of spin. The collective rotation acts on the ladder coordinate only.

Measure total spin. The nonsymmetric result occurs with probability p and leaves v_j in the multiplicity register after discarding the spin coordinate. This construction is basis independent. For a converse take independent Haar rotations of every shot and a uniform location. Averaging removes cross terms between inequivalent spin sectors and completely mixes each spin coordinate. The symmetric branch carries no information about j. Revealing all sector flags in advance can only help. It therefore suffices to bound procedures on t copies of v_j. For achievability the flags can be read as they arrive.

## The first informative shot

Write P(S) for projection onto the coordinate subspace supported in S with zero sum. Take every subset S of size M+1. On the standard space orthogonal to the all-ones vector, the operators

```math
K_S=\sqrt{\frac{n-1}{M\binom n{M+1}}}\,P(S)
```

form a complete instrument. Their squared sum is permutation invariant and has trace n−1. Every permutation-invariant matrix has constant diagonal and constant off-diagonal, so this proves completeness on the standard space. Only subsets containing j can occur. Record S and identify its zero-sum space with the memory. Conditional on any such S the normalized memory states are the M+1 regular simplex vectors with pairwise inner product −1/M.

## A receiver that works for every stopping time

For a list of unit vectors with Gram matrix G, any decomposition G=sI+R with R positive semidefinite defines a coherent transformation to distinct orthogonal successful labels with probability s, and failure states of Gram R. This follows by mapping the vectors to the direct sum of the orthogonal label amplitudes and a factorization of R. Equal Gram matrices give an isometry on their spans, extended with ancillas. Conversely unambiguous identification leaves a positive semidefinite residual after subtraction of the diagonal of success probabilities.

After an odd number of informative shots, a still undecided receiver holds the simplex. With the next v_j the pairwise overlap becomes positive r=1/[M(n−1)]. Subtract success s=1−r. The residual is r times the all-ones matrix, leaving identical failure states. After an even positive number, the next v_j restores overlap −1/(n−1). Subtract success s=1−M/(n−1), leaving failure probability M/(n−1) and the same normalized simplex as before. The failure ranks alternate between one and M. The product of these factors is precisely F(t). Symmetric shots can be discarded without affecting the running state. Classical storage includes S, the parity and any detected label. The construction charges full joint operations within shots and arbitrary control of basis transformations. It does not imply implementation by passive optics.

## Two shots with ten ports

Orthogonal emissions produce an informative flag with probability 9/10. If at most one flag appears, abstention is certain. Two informative flags leave failure 1/(9M). Hence total abstention is 0.19+0.09/M. The three cases M=1, 3 and 9 give 28%, 22% and 20% respectively.

Continue with [how a single memory boundary constrains every receiver](memory.md).

[Overview](../README.md) · [Model and theorem](result.md) · [How a single memory boundary constrains every receiver](memory.md) · [Sources](../references/README.md)
