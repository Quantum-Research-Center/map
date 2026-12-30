## How much is there to learn from a quantum system?

Before a coin is tossed you lack one bit, and before a loaded coin is tossed you lack less. Shannon's entropy measures this: for probabilities \(p_k\) it is \(-\sum_k p_k \log_2 p_k\), the average number of yes–no questions needed to find the result when many are asked about together. For a quantum system the same idea meets a difficulty. Which probabilities? Each measurement has its own, and even a perfectly known state gives random results in most bases.

## The definition

A [[density-operator|density operator]] \(\rho\) has eigenvalues \(\lambda_k \ge 0\) that add to 1, so they are probabilities, and they belong to the state alone and to no particular measurement. The von Neumann entropy is their Shannon entropy:

\[
S(\rho) = -\sum_k \lambda_k \log_2 \lambda_k = -\operatorname{tr}(\rho \log_2 \rho),
\]

with \(0 \log_2 0 = 0\). With logarithms to base 2, the unit is the bit.

The eigenbasis of \(\rho\) is the special basis that the question above was looking for. Any other measurement onto basis vectors gives results that are at least as random. So \(S(\rho)\) is the least uncertainty that such a measurement can have.

## What follows at once

- **Pure states have entropy zero,** because their eigenvalues are 1 and zeros. There is nothing left to learn about them, even though most measurements on them are random.
- **The largest value** in dimension \(d\) is \(\log_2 d\), reached only when all eigenvalues equal \(1/d\).
- **A unitary changes nothing,** because it keeps the eigenvalues. A closed system never gains or loses entropy.
- **Independent systems add:** \(S(\rho \otimes \sigma) = S(\rho) + S(\sigma)\), because the eigenvalues multiply and the logarithm turns products into sums.
- **Mixing does not reduce it:** if states \(\rho_i\) are prepared with probabilities \(p_i\) and the label is lost, the entropy is at least the average \(\sum_i p_i S(\rho_i)\).

## A whole with less entropy than its parts

For classical variables a pair is never more certain than either member: whoever knows both knows each. Quantum systems break this rule. The [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\) is pure, so its entropy is 0. Each half has the density operator \(\tfrac12 I\), with entropy 1.

For a pure state of two systems \(A\) and \(B\), the two halves always have the same entropy. The [[schmidt-decomposition|Schmidt decomposition]] writes the state as

\[
\ket\Psi = \sum_k \sqrt{\lambda_k}\, \ket{a_k}\ket{b_k}
\]

with orthonormal vectors on both sides, and then \(\rho_A\) and \(\rho_B\) have the same eigenvalues \(\lambda_k\). Their common entropy is 0 for a product state and grows with the correlation between the halves. This is the [[entanglement-entropy|entanglement entropy]].

So what the pair adds to the entropy of one half can be negative: for a Bell pair \(S(AB) - S(B) = 0 - 1 = -1\). The [[conditional-quantum-entropy|conditional entropy]] gives this number a meaning.

## A worked example

A machine sends \(\ket0\) or \(\ket+ = (\ket0 + \ket1)/\sqrt2\), each with probability \(\tfrac12\). The density operator is

\[
\begin{aligned}
\rho &= \begin{pmatrix} \tfrac34 & \tfrac14 \\ \tfrac14 & \tfrac14 \end{pmatrix}, \\
\lambda_\pm &= \frac{2 \pm \sqrt2}4 \approx 0.854,\ 0.146 .
\end{aligned}
\]

Its entropy is

\[
\begin{aligned}
S(\rho) &\approx 0.854 \cdot 0.228 + 0.146 \cdot 2.771 \\
&\approx 0.601 .
\end{aligned}
\]

Compare three numbers.

- The machine's choice is a fair coin: 1 bit.
- Measuring in the basis \(\ket0, \ket1\) gives probabilities \(\tfrac34\) and \(\tfrac14\): about 0.811 bits.
- The entropy of the state: 0.601 bits.

The first is larger than the last because \(\ket0\) and \(\ket+\) overlap. They cannot be told apart with certainty, so part of the coin toss can never be recovered from the particles. By [[holevo-bound|Holevo's bound]] no measurement extracts more than 0.601 bits per particle about which state was sent.

The number has a second meaning. The machine's output over a long run can be stored in fewer qubits than it was sent in. [[schumacher-compression-theorem|Schumacher's theorem]] says that about 0.601 qubits per particle are enough, with an error that vanishes as the run gets longer, and that fewer are not. A thousand particles fit in a little more than 601 qubits, even if whoever compresses them does not know which states were sent.

## Entropy and heat

Von Neumann found the formula in 1927 through thermodynamics, two decades before Shannon's theory of information. Multiplied by Boltzmann's constant, and with the natural logarithm, it is the entropy of statistical mechanics for a system in equilibrium. Among all states with a given average energy, the [[thermal-states|thermal state]] has the largest. In the other direction, [[landauer-principle|Landauer's principle]] says that erasing information has a least cost in heat.

## Where it leads

Entropies of several systems obey [[entropy-inequalities|inequalities]] that limit how correlations can be shared, the most important being [[strong-subadditivity|strong subadditivity]]. The [[quantum-relative-entropy|relative entropy]] compares two states and contains most other entropies as special cases. The best rates of communication over many uses of a noisy channel are given by formulas built from \(S\).

The chapter [Quantum Entropy](/education/information/11-quantum-entropy.html) of Quantum Information develops these properties with proofs.
