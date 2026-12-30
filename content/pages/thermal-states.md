## What is the state of something that has been left alone in a warm room?

A cup of coffee left on a table forgets how it was made. After a while only the temperature of the room matters. A quantum system in contact with large surroundings does the same: whatever its first state was, it usually ends in one that is fixed by its [[hamiltonian|Hamiltonian]] and the temperature. This is the thermal state, also called the Gibbs state.

## The state

At temperature \(T\) let \(\beta = 1/k_BT\), where \(k_B\) is Boltzmann's constant. The thermal state is the [[density-operator|density operator]]

\[
\gamma = \frac{e^{-\beta H}}{Z}, \qquad Z = \operatorname{tr} e^{-\beta H} .
\]

In the energy basis, \(H\ket{E_n} = E_n\ket{E_n}\), it is diagonal:

\[
\gamma = \sum_n p_n \ketbra{E_n}{E_n}, \qquad p_n = \frac{e^{-\beta E_n}}Z .
\]

So each level is occupied with a probability that falls with its energy, and between two levels only their difference counts: \(p_m/p_n = e^{-\beta(E_m - E_n)}\). There are no superpositions of different energies, and since \(\gamma\) commutes with \(H\) it does not change in time.

The number \(Z\), the partition function, makes the probabilities add to 1. It holds more than that. The average energy, for example, is \(-\,d\ln Z/d\beta\).

## Two extremes

- **Very hot,** \(\beta \to 0\): all \(p_n\) become equal. In dimension \(d\) the state is \(I/d\), about which nothing is known.
- **Very cold,** \(\beta \to \infty\): only the lowest level survives. If it is a single state, \(\gamma\) becomes the pure ground state.

What counts as cold depends on the system. The gap \(\Delta\) between the lowest two levels sets the scale, and the system is in its ground state, nearly, when \(k_BT\) is much smaller than \(\Delta\).

## Why this state and no other?

Of all states with the same average energy, it is the one with the largest [[von-neumann-entropy|entropy]]. It claims to know nothing beyond the energy. The proof is short. Measure entropy with the natural logarithm, and let \(\rho\) be any state. Its [[quantum-relative-entropy|relative entropy]] to \(\gamma\) is never negative, and \(\ln\gamma = -\beta H - \ln Z\), so

\[
\begin{aligned}
0 &\le \operatorname{tr}\rho\,(\ln\rho - \ln\gamma) \\
&= -S(\rho) + \beta\operatorname{tr}(\rho H) + \ln Z .
\end{aligned}
\]

The right side is zero for \(\rho = \gamma\) and only for it. If \(\rho\) has the same average energy as \(\gamma\), the last two terms are the same for both, and what is left says \(S(\rho) \le S(\gamma)\).

Read differently, the same line says that \(\gamma\) has the smallest free energy \(F = \langle H \rangle - k_BT\,S\) at the given temperature. A system at low temperature settles for low energy, at high temperature for high entropy, and the thermal state is the best compromise.

There is a second reason. No work can be drawn from a thermal state by any cycle that acts on the system alone, not even with many copies at once. Of all states only thermal ones, and ground states, have this property.

## A worked example

Take a qubit with energies 0 and \(\Delta\). Then \(Z = 1 + e^{-\beta\Delta}\), and the upper level is occupied with probability

\[
p_1 = \frac{1}{e^{\beta\Delta} + 1} .
\]

A superconducting qubit with a frequency of 5 GHz has \(\Delta/k_B = hf/k_B \approx 0.24\) K. Compare three temperatures.

- At 300 K, \(p_1 \approx 0.4998\). The qubit is as good as random, and no program could start on it.
- At 1 K, \(p_1 \approx 0.44\). Even one degree above absolute zero is far too warm.
- At 20 mK, \(p_1 \approx 6 \times 10^{-6}\). The qubit is reliably in \(\ket0\).

This is why such processors are kept in refrigerators at about 20 mK. Measured populations are larger than the last value, about \(10^{-3}\) in a careful experiment of 2015 (Jin and co-authors), which shows that the qubit is not in equilibrium with the metal it sits on.

An optical transition at 400 THz has \(\Delta/k_B \approx 19\,000\) K. An atom in a room at 300 K is already in its ground state, as far as this transition is concerned. This is one reason why trapped ions and atoms can work without a cold apparatus. They are cooled with lasers to slow their motion, whose energies are much smaller.

## Part of a larger whole

A closed system that starts in a pure state stays pure and never becomes thermal. A small part of it can. If the whole is large and its Hamiltonian is not of a special kind, the [[reduced-density-operator|reduced state]] of the part comes to look thermal, with the rest acting as its surroundings. How and when this happens is the question of [[thermalization|thermalization]].

A pure state of two copies of the system can even be chosen so that each copy alone is exactly thermal:

\[
\frac1{\sqrt Z}\sum_n e^{-\beta E_n/2}\ket{E_n}\ket{E_n} .
\]

Its entropy lies entirely in the entanglement.

## Where it leads

In [[quantum-thermodynamic-resources|quantum thermodynamics]] thermal states are what is free, and everything else is a resource that can do work. [[quantum-heat-engines|Heat engines]] run between two of them, and [[landauer-principle|Landauer's principle]] sets the least heat for erasing a bit. Preparing the thermal state of a many-body system on a quantum computer is the task of [[quantum-gibbs-sampling|quantum Gibbs sampling]].
