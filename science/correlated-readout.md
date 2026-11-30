# Binary copy cost under correlated detector errors

A detector can report a fair bit at every site while still preserving information in the joint record. This chapter gives the copy cost of distinguishing a known Haar-typical pure state from the maximally mixed state when a calibrated additive error law couples the reports within each copy.

## The reporting model and result

Keep the one-use destructive local projective measurements and the deterministic copy budget of the [binary experiment](binary-sample-law.md). Each source copy independently draws an unobserved error vector $`e`$ from a supplied law $`\mu`$ on $`\{0,1\}^n`$. On site $`j`$ the reported bit is the ideal outcome XOR $`e_j`$. The vector is drawn before acquisition, independently of the source and protocol randomness. Its coordinates are tied to physical sites. The detector uses those coordinates without any additional setting- or outcome-dependent noise draw. An axis chosen in response to an earlier report, and the ideal outcome in that axis, can still be statistically dependent on the vector. No detector output other than the reported bits is available.

Let $`d=2^n`$ and define the centered collision probability

```math
V(\mu)=\sum_e \mu(e)^2-d^{-1}.
```

**Theorem.** Fix a conditional error cap $`0\lt\alpha\lt 1/2`$. For every prescribed nonuniform law $`\mu`$, with Haar probability at least $`1-e^{-60n^2}-C/n`$ over the supplied target,

```math
\frac{c_\alpha}{n^4 V(\mu)}
\le N_{\mathrm{opt}}(\psi,\mu,\alpha)
\le \left\lceil\frac{C_\alpha n^4}{V(\mu)}\right\rceil .
```

The constants can be chosen uniformly in the law. In particular, the statement allows a different calibrated law at each width. The lower bound permits adaptive axes, site orders, interleaving and stopping. A fixed computational basis and classical likelihood test attain the upper bound. Computing the target's noisy likelihood can take exponential classical time. If $`V(\mu)=0`$, every permitted transcript is independent of the source and the copy budget is infinite.

The centered collision factor already appears in the average-case distance of fixed noisy measurements [Maciejewski, Puchała, and Oszmaniec](../references/REFERENCES.md#average-case-distances). Here it controls the copy budget after optimizing the measurement around the known target. We keep the existing sharper product-noise bounds and their separate fidelity and state-design results under the hypotheses of those chapters.

## Complete transcripts with correlated reports

First fix the protocol's random seed. After the original protocol records its decision, fill all unread sites, including on copies still unused within its $`N`$-copy budget, using fixed local bases. The original transcript and decision are recovered by running the stopping rule on the filled record. Thus a relative-entropy upper bound on the filled record is also sufficient for the decision.

In a fixed full branch $`t`$, all chosen axes and site orders are fixed, even if prompted by reports from other copies. Write $`y_{ij}`$ for the reported bit on site $`j`$ of copy $`i`$, and let $`P_{ij,b}(t)`$ be the corresponding ideal local projector for outcome $`b`$. The fixed branch requires the ideal bit $`y_{ij}\oplus e_j`$ for a given error vector. Projectors for different sites act on distinct factors. Summing over the independent vectors on the copies gives a product of trace-one effects, one per copy,

```math
E_i(t)=\sum_e\mu(e)\bigotimes_{j=1}^n P_{ij,y_{ij}\oplus e_j}(t)
     = U_i(t)\mathrm{diag}(\mu) U_i(t)^\dagger .
```

Here $`U_i(t)`$ is the product of local basis changes with its columns ordered by the reported bits. The resulting probability on source states $`\rho_1,\dots,\rho_N`$ is $`\prod_i\mathrm{tr}(\rho_i E_i(t))`$, conditional on the seed. Marginalizing a stopped record would produce a joint sum over correlated errors. Completing the record lets us retain the same fixed spectrum for every factor.

Under the maximally mixed source every full branch has conditional probability $`d^{-N}`$. For the target source define $`\ell_i(t)=d\langle\psi|E_i(t)|\psi\rangle`$. The complete likelihood ratio against the mixed source is $`\prod_i\ell_i`$, and the ratio to the hybrid replacing only copy $`i`$ by the mixed state is $`\ell_i`$. The [hybrid argument](binary-sample-law.md#2-a-transcript-identity-that-covers-arbitrary-interleaving) gives $`D(P\|Q)\le N\delta^2`$ when every $`|\ell_i-1|`$ is at most $`\delta`$. This works even if some target probabilities vanish, since the hybrids dominate the target law and the ratios are bounded on its support. For uniform $`\mu`$, all effects equal $`I/d`$, proving the no-signal case.

## A uniform bound at the centered scale

Let $`A=\mathrm{diag}(\mu)-I/d`$. Then $`\mathrm{tr}(A)=0`$, $`\|A\|_2^2=V(\mu)`$, and $`\|A\|_\infty\le\sqrt{V(\mu)}`$. The [Gaussian moment bound](uniform-concentration.md#2-a-normalized-gaussian-moment-bound) applied to $`UAU^\dagger`$ gives, for each product unitary $`U`$ and positive integer $`k`$,

```math
\left\|d\langle\psi|UAU^\dagger|\psi\rangle\right\|_{L^{2k}}
\le (2\sqrt{k}+3k)\sqrt{V(\mu)} .
```

Take a Frobenius-norm $`\eta`$-net of $`U(2)`$ with $`\eta=1/(8nd)`$. By the volume bound in eight real dimensions, its size is at most $`(1+2\sqrt 2/\eta)^8`$. The log of the product net size is at most $`50n^2`$. Replacing all one-site unitaries by net points changes the centered likelihood by at most $`2dn\eta\|A\|_\infty\le\sqrt{V(\mu)}/4`$. Both the net scale and the likelihood estimate apply even when $`V(\mu)`$ is arbitrarily small.

Take $`k=32n^2`$. By Markov's inequality at threshold $`1024 n^2\sqrt{V(\mu)}`$ on the net, followed by a union bound and extension to all product unitaries, the likelihood deviation satisfies

```math
\sup_U \left|d\langle\psi|UAU^\dagger|\psi\rangle\right|
\le \delta=2048 n^2\sqrt{V(\mu)}
```

except on a set of Haar measure at most $`e^{-60n^2}`$. Once the event holds, the axes and all the choices of a protocol can depend on the target. By coarse-graining to its decision, the transcript relative entropy must be at least $`(1-2\alpha)\log[(1-\alpha)/\alpha]`$ when both error probabilities are at most $`\alpha`$. This proves the lower bound.

## A fixed-basis test and a small-ball bound

Measure every qubit in the computational basis. Its target law $`p`$ is the convolution of the ideal Born distribution with $`\mu`$, whereas the mixed-state law $`u`$ is uniform. For a subset $`S`$ of sites, write $`\widehat\mu(S)=\sum_e\mu(e)(-1)^{\sum_{j\in S}e_j}`$ and $`m_S=\langle\psi|Z_S|\psi\rangle`$. Walsh convolution and Parseval give

```math
Q_\psi=\chi^2(p\|u)=\sum_{S\ne\varnothing}
  |\widehat\mu(S)|^2 m_S^2,
\qquad
\sum_{S\ne\varnothing}|\widehat\mu(S)|^2=d V(\mu).
```

A single Fourier mode can carry all that weight. To control the lower tail without a spread assumption, use the same one-dimensional Haar law for every nonempty $`S`$. The operator $`Z_S`$ has two eigenspaces of equal dimension $`a=d/2`$, so $`(1+m_S)/2`$ has the beta law with parameters $`(a,a)`$. The density of $`m_S`$ peaks at zero with value $`\Gamma(a+1/2)/(\sqrt\pi\,\Gamma(a))\le\sqrt{a/\pi}`$. The inequality follows by applying Jensen's inequality to the square root of a gamma random variable of shape $`a`$ and unit scale. The second Haar moment gives $`\mathbb E m_S^2=1/(d+1)`$. Consequently, for $`0\lt\lambda\lt 1`$,

```math
\Pr\left\{m_S^2\le \frac{2\lambda}{d+1}\right\}
\le 2\sqrt{\lambda/\pi}.
```

If $`Q_\psi\le\lambda\,dV(\mu)/(d+1)`$, at least half of the nonempty Fourier weight occurs on modes satisfying the event above. The expected weight fraction on such modes is at most $`2\sqrt{\lambda/\pi}`$. Markov's inequality on that fraction gives a failure bound $`4\sqrt{\lambda/\pi}`$, without any independence requirement among the $`m_S`$. Taking $`\lambda=(2n)^{-2}`$ gives $`Q_\psi\ge c V(\mu)/n^2`$ with failure probability at most $`C/n`$.

On the uniform likelihood event, $`dp(x)\le 1+\delta`$ for every outcome. In the convention $`H^2(p,u)=\sum_x(\sqrt{p(x)}-\sqrt{u(x)})^2`$,

```math
H^2(p,u)
=\frac{1}{d}\sum_x\frac{(dp(x)-1)^2}{(\sqrt{dp(x)}+1)^2}
\ge \frac{Q_\psi}{(\sqrt{1+\delta}+1)^2}.
```

The denominator is at most $`4(1+\delta)`$. Since $`V(\mu)\le 1`$, the Hellinger distance squared is at least $`c' V(\mu)/n^4`$ on the two good events. The likelihood test takes independent complete records and compares their product likelihood to the uniform likelihood. Its two conditional errors are bounded by the affinity to the power $`N`$, which is at most $`\exp(-N H^2/2)`$. This proves the upper bound. The experiment uses the calibrated law and the classical target description as supplied inputs. It charges every copy and one local measurement per qubit per copy.

## Detectors with the same local error rates

For independent flips of equal probability $`q`$, $`V(\mu)=[(1-q)^2+q^2]^n-2^{-n}`$. For $`q=1/2`$ the detector is uniform and the signal is exactly zero.

For a symmetric Markov detector, take $`e_1`$ uniform and let each successive coordinate differ from its predecessor with a fixed transition probability $`\eta`$, independently for the $`n-1`$ transitions. Each error bit still has marginal probability $`1/2`$. The map from the initial bit and the transition bits to the error string is a bijection, so

```math
V(\mu)=\tfrac12[(1-\eta)^2+\eta^2]^{n-1}-2^{-n}.
```

At fixed $`0\lt\eta\lt 1/2`$ the finite copy exponent is $`-\log[(1-\eta)^2+\eta^2]`$. At $`\eta=0`$ the detector flips either all sites or none, with equal probability, and polynomially many copies suffice. In that case, every even parity is preserved by the detector. Local calibrations give the same marginal error for all three detectors.

One can even match many-site marginals of the uniform law while retaining a signal. For an error uniform on an $`m`$-dimensional binary linear subspace, the nonzero Fourier coefficients are exactly its dual code, and $`V(\mu)=2^{-m}-2^{-n}`$. If the dual has minimum distance $`r`$, all marginals on fewer than $`r`$ sites are uniform. These examples concern within-copy correlations in a calibrated additive detector. Setting-dependent detector errors and correlations across successive copies need a different transcript analysis, and the general fidelity-verification problem uses a distinct promise.
