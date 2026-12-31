## How do you write down that a particle appears?

An atom gives off light: before there was no photon, afterwards there is one. A [[wavefunction|wavefunction]] for a fixed number of particles cannot describe this. It has a place for each particle, and the number of places never changes.

In 1927 Dirac used two operators that do just this. One adds a particle to a given state of motion, the other takes one away. They turned out to be the simplest language for many particles, even when the number stays fixed.

## The two operators

Think of a set of boxes, one for each state a particle can be in, and say how many particles each box holds. Physicists call a box a mode, and the space of all such lists is [[fock-space|Fock space]]. For one mode, with \(n\) particles in it,

\[
\begin{aligned}
a^\dagger\ket n &= \sqrt{n+1}\,\ket{n+1}, \\
a\ket n &= \sqrt n\,\ket{n-1} .
\end{aligned}
\]

The first is the creation operator and the second the annihilation operator. On an empty mode \(a\ket0 = 0\), since there is nothing to take away. Doing one after the other counts the particles: \(a^\dagger a\ket n = n\ket n\).

The order matters. Adding and then removing gives \(n + 1\), removing and then adding gives \(n\). The difference is always one:

\[
[a, a^\dagger] = aa^\dagger - a^\dagger a = 1 .
\]

These are the same operators that climb the ladder of the [[quantum-harmonic-oscillator|harmonic oscillator]]. A mode with \(n\) bosons and an oscillator on its \(n\)th step are the same mathematics.

## Why the square roots matter

The factor \(\sqrt{n+1}\) means that adding a particle is more likely when others are there already. The probability grows with its square, \(n + 1\). An excited atom in an empty mode gives off a photon at some rate; with a million photons present it does so a million times faster, and into the same mode. This is stimulated emission, the principle of the [[laser|laser]]. The 1 that is left when \(n = 0\) is [[spontaneous-emission|spontaneous emission]].

## Fermions change one sign

For electrons and other [[fermions|fermions]] the minus sign in the rule becomes a plus:

\[
cc^\dagger + c^\dagger c = 1, \qquad c^\dagger c^\dagger = 0 .
\]

The second equation says that adding a particle twice to the same mode gives nothing at all. This is the [[pauli-exclusion-principle|Pauli exclusion principle]] in one line. For two different modes the order gives a sign, \(c_1^\dagger c_2^\dagger = -c_2^\dagger c_1^\dagger\). The wavefunction of many electrons has to change sign whenever two are exchanged, and here that is taken care of without being written out.

## A worked example

Two particles arrive at a [[beam-splitters|beam splitter]] at the same time, one from each side. Each has equal chances of leaving by exit 1 or exit 2. Where do they go?

The beam splitter turns the operators of the entrances into sums over the exits:

\[
\begin{aligned}
a^\dagger &\to \tfrac{1}{\sqrt2}\big(c_1^\dagger + c_2^\dagger\big), \\
b^\dagger &\to \tfrac{1}{\sqrt2}\big(c_1^\dagger - c_2^\dagger\big) .
\end{aligned}
\]

The two particles are \(a^\dagger b^\dagger\ket0\). Multiplying out gives

\[
\begin{aligned}
\tfrac12\big(&c_1^\dagger c_1^\dagger - c_2^\dagger c_2^\dagger \\
&- c_1^\dagger c_2^\dagger + c_2^\dagger c_1^\dagger\big)\ket0 .
\end{aligned}
\]

**Bosons.** The order does not matter, so the last two terms cancel. What remains is both particles in exit 1 or both in exit 2, each with probability one half. They never leave separately.

**Fermions.** The first two terms are zero, and the last two add up. The particles always leave separately, one by each exit.

**Ordinary balls** would leave separately half of the time.

With photons this is the [[hongoumandel-effect|Hong–Ou–Mandel effect]], seen in 1987. No force acts between the photons. The result follows from the rule for exchanging two operators.

## Writing down a whole material

A particle that hops from place 1 to place 2 is removed from one and added to the other, \(a_2^\dagger a_1\). A force between two particles in the same place counts the pairs there. With such pieces the energy of a complicated system fits on one line. Electrons hopping through a crystal with a cost \(U\) for sharing a site give the [[hubbard-model|Hubbard model]],

\[
\begin{aligned}
H = &-J\sum_{\langle i,j\rangle,\,s} c_{i,s}^\dagger c_{j,s} \\
&+ U\sum_i n_{i\uparrow}n_{i\downarrow} .
\end{aligned}
\]

It holds for two electrons as for \(10^{23}\). Easy to write is not easy to solve: this model is still not fully understood in two dimensions.

To put electrons on a quantum computer, their operators have to be turned into operations on qubits, with the signs kept right. The oldest way is the [[jordan-wigner-transformation|Jordan–Wigner transformation]] of 1928.

## Where it leads

Writing all of many-particle physics this way is [[second-quantization|second quantization]]. Giving every point of space its own pair of operators leads to [[quantum-fields|quantum fields]]. For particles that do not interact, averages of long products are reduced to pairs by [[wick-theorem|Wick's theorem]], the root of every Feynman diagram.

The chapter [Indistinguishable Systems](/education/foundations/14-identical-particles.html) of Quantum Foundations explains where the two kinds of particle come from.
