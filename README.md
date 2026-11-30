# Noisy Local Certification

**How many copies are needed to recognize a fully known quantum state when every qubit produces one imperfect local report?**

For a Haar-typical pure target, independent detector flips at a fixed nonzero rate make even target-versus-maximally-mixed discrimination exponentially expensive. Knowing the target, choosing every measurement basis around it, using classical feedback across interleaved copies, and performing unlimited classical computation do not remove this cost.

If each independently reported bit flips with probability $`0\lt q\lt 1/2`$, the optimal binary copy count at fixed error has rate

```math
N_{\mathrm{opt}}
=\bigl[(1-q)^2+q^2\bigr]^{-n+o(n)}.
```

The acquisition model permits one destructive local projective measurement per input qubit. All accessed copies count. Repeated nondestructive readout, ancilla redundancy and coherent processing are additional resources, treated explicitly in the scientific account.

Sitewise error rates can miss information in the joint record. With a calibrated additive error law that may correlate reports within each copy, the binary copy count is the reciprocal of its centered collision probability up to polynomial factors. A detector can randomize every individual bit and still leave enough joint information for the test. [Correlated readout](science/correlated-readout.md)

## Main results

| Question | Result |
|---|---|
| Can target knowledge and adaptive local bases avoid the binary cost? | A simultaneous product-effect bound and a complete-transcript hybrid argument give a converse for every allowed strategy, including interleaved copies. |
| Is the exponential rate attainable? | A fixed computational basis and a classical likelihood test attain it. The upper bound concerns sample complexity; classical computation can be exponential. |
| What changes when detector errors are correlated? | The joint error law controls the optimal binary copy rate, including when every marginal report is fully randomized. |
| When can full fidelity certification use polynomially many copies? | For generic targets, exact-target certification at fixed tolerances has the noise budget $`nq_n=O(\log n)`$. Robust completeness has an explicit verifier-gap condition. |
| Does the binary theorem require an exponentially long preparation circuit? | A quantitative approximate-design transfer supplies polynomial-size circuit ensembles. This does not imply shallow circuits or efficient classical likelihood evaluation. |
| What changes if more quantum control is available? | Local redundancy, supplied inverse preparation and global acquisition measurements provide distinct, resource-accounted comparisons. |

Ideal local constant-copy certification and fixed-measurement noise suppression are established prior results. This account develops the optimum over target-informed adaptive measurements and its certification consequences. See [related work](references/RELATED_WORK.md) for the exact comparison and attribution.

## Read the science

Start with [the experiment, assumptions and theorem map](science/model-and-results.md). The [science index](science/README.md) connects the complete proofs, fidelity threshold, circuit-design extension and acquisition/control comparisons. The [reference list](references/REFERENCES.md) gives source versions and theorem locations.

The sister project [Quantum Shallow Circuit Certification](https://github.com/GoGoKo699/Quantum-Shallow-Circuit-Certification) studies the same bit-flip detector in a circuit experiment with product probes and forward replay. [Compare the two acquisition models](science/noisy-readout-sister.md).

## Learn the mechanism

The [conceptual introduction](learning/README.md) starts with one imperfect measurement bit and builds toward the many-qubit sample law. Follow the shared [30-milestone map](learning/MILESTONES.md), with 12 foundation milestones and 18 developing the contribution. John Watrous's *The Theory of Quantum Information* (2018) is the single educational anchor; the [source bridge](learning/WATROUS_BRIDGE.md) identifies selected readings, translates notation and connects them to the project-specific arguments.

## Reproduce the finite checks

With Python 3.12 and the pinned dependency installed:

```bash
python -m pip install -r requirements.txt
python code/verify.py
```

The [verification guide](verification/README.md) gives the finite checks, expected outputs and hosted-rendering procedure. The [implementation guide](code/README.md) explains the independent physical instruments, likelihood identities, Haar moments, correlated reporting checks and noise-inverted fidelity score behind the saved numerical report. Universal probability and asymptotic claims are proved analytically.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
