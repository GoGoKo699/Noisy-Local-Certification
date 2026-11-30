# From noisy state records to shallow-circuit tests

An independent bit flip can obscure a generic state's probabilities without erasing a structured circuit test's signal. The two experiments use the same detector: one destructive local projective measurement per site, followed by an independent flip with known probability $`q`$. They differ in how the input to that detector is obtained.

## What enters the detector

In [Noisy Local Certification](model-and-results.md), the verifier is given the description of a known pure target and independent copies of a fixed source. The task is to distinguish the target from the maximally mixed state. For typical Haar targets, the [product-effect estimate](uniform-concentration.md) controls the likelihood of every permitted local record, including measurements chosen after the target is known. The [transcript argument](binary-sample-law.md) shows that adaptive choices and interleaving copies preserve the exponential copy cost at fixed # From noisy state records to shallow-circuit tests

An independent bit flip can obscure a generic state's probabilities without erasing a structured circuit test's signal. The two experiments use the same detector: one destructive local projective measurement per site, followed by an independent flip with known probability $`q`$. They differ in how the input to that detector is obtained.

## What enters the detector

In [Noisy Local Certification](model-and-results.md), the verifier is given the description of a known pure target and independent copies of a fixed source. The task is to distinguish the target from the maximally mixed state. For typical Haar targets, the [product-effect estimate](uniform-concentration.md) controls the likelihood of every permitted local record, including measurements chosen after the target is known. The [transcript argument](binary-sample-law.md) shows that adaptive choices and interleaving copies preserve the exponential copy cost 0\lt q\lt1/2`$. Its rate is $`-\log[(1-q)^2+q^2]`$.

In [Quantum Shallow Circuit Certification](https://github.com/GoGoKo699/Quantum-Shallow-Circuit-Certification), the verifier can prepare a fresh product state, call an unknown circuit repeatedly on that register, and measure each qubit in its preparation basis. The device is a fixed unitary of bounded depth. The task is to test identity against a circuit whose channel is at least $`\varepsilon`$ away in unhalved diamond norm. Ideal identity returns the prepared signs with certainty. A far device produces an ideal mismatch with a probability bounded below using the shallow circuit's light cones and the choice of repeat lengths.

| | Known-state copy experiment | Shallow-circuit return experiment |
| --- | --- | --- |
| Resource | One independent source copy | A fresh probe and $`r`$ device calls on the same register |
| Ideal readout under the reference | A target-dependent outcome distribution | The prepared signs |
| Useful statistic | Target-to-mixed transcript likelihood | Number of reported signs that differ from their preparations |

## Count the mismatches

Write $`s=1-2q`$. On a single block with $`w`$ ideal mismatches, the number of reported mismatches has conditional mean $`nq+sw`$ and conditional variance $`nq(1-q)`$. Each match contributes a Bernoulli report of mean $`q`$. Each mismatch contributes one of mean $`1-q`$. Those reports are independent conditional on the ideal signs, even when the circuit has entangled its outputs. In particular, retaining the count exposes the degree-one detector response $`s`$ (the attenuation for an individual reported sign). Under identity, the chance of obtaining an entire apparently correct string is $`(1-q)^n`$. Reducing the record to this one event can discard the evidence in the count.

Suppose a far device makes at least one ideal mismatch per fresh block with probability at least $`p`$. Over $`B`$ blocks, the number of blocks with an ideal mismatch stochastically dominates a binomial variable with parameters $`B,p`$. The total number of ideal mismatches is at least that number. The observed total has the calibrated identity mean $`Bnq`$. Thresholding its excess gives a test with bounded error using

```math
B=O\!\left(\frac{1}{p}+
\frac{nq(1-q)}{(1-2q)^2p^2}\right).
```

The first term pays for seeing enough ideal mismatches. The second bounds fluctuations from the detector. With no flips only the first term remains. At $`q=1/2`$ the reports are independent of the ideal signs and the detector supplies no evidence. The [shallow-circuit proof](https://github.com/GoGoKo699/Quantum-Shallow-Circuit-Certification/blob/main/science/noisy-readout.md) substitutes the replay block's mismatch probability and charges every device call. When every output is measured in its preparation basis, the resulting worst-case call bound is sharp up to depth-dependent constants for $`K`$ up to $`\lceil\sqrt n/\varepsilon\rceil`$, with $`K`$ the maximum repeat length. A depth-one rotation gives the lower bound even when the verifier retains all labels and chooses later blocks using the observed history.

Allowing independent choices of preparation and output bases changes the query law. At fixed positive detector error and any fixed depth $`h`$, the optimal call cost at the same replay caps is $`\Theta_{h,q}(n^{3/2}/(K\varepsilon^2))`$. The test uses two batches with the same chosen settings to estimate the sum of squared shifts in the individual output means. The lower bound allows the terminal measurement axes to depend on earlier reports. Both bounds concern product probes, consecutive forward calls without intervening operations, and one local report per measured site.

The circuit result concerns calibrated terminal readout on a repeatable unitary. Coherent replay can build circuit-dependent evidence *before* acquisition. Direct access to independent state copies supplies no such replay operation. The polynomial call cost at fixed detector noise for shallow-circuit return tests and the exponential generic-state copy cost therefore describe two different acquisition experiments.
