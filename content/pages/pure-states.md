## What is it to know everything about a quantum system?

If you know everything about a classical system, you can predict every measurement on it. Probabilities appear only when something has been left out. In quantum mechanics one can know all there is to know and still be unable to predict most results. The states of greatest possible knowledge are called pure.

## One vector, up to a phase

A pure state is given by a single [[state-vectors|state vector]] \(\ket\psi\) of length one. Two vectors that differ only by a phase, \(\ket\psi\) and \(e^{i\alpha}\ket\psi\), give the same probabilities for everything and are the same state.

The [[projectors|projector]] \(\ketbra\psi\psi\) removes this double counting, because the phase cancels in it. So a pure state can also be described as a projector onto a line. In this form it is a special case of a [[density-operator|density operator]], the general description of a state.

## Some question has a certain answer

For every pure state there is a measurement whose result is certain: ask "is the system in the state \(\ket\psi\)?" The probability of yes is \(|\braket\psi\psi|^2 = 1\).

The answers to other questions are not certain. For a qubit in \(\ket0\), the measurement in the basis \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\) gives each result half the time. This is not ignorance of a detail. If the state is pure, there is no further fact about the system, in quantum mechanics, that would improve the prediction.

A state for which no such question exists is mixed. A qubit that is \(\ket0\) or \(\ket1\) by the toss of a coin gives every yes–no question about a single state the probability \(\tfrac12\).

## Three ways to recognise one

For a density operator \(\rho\) the following say the same.

- **It is a projector:** \(\rho^2 = \rho\).
- **Its purity is 1:** \(\operatorname{tr}\rho^2 = 1\). For every other state the purity is smaller.
- **It is not a mixture:** \(\rho\) cannot be written as \(p\rho_1 + (1-p)\rho_2\) with two different states and \(0 < p < 1\).

The link between them is the eigenvalues \(\lambda_k\) of \(\rho\), which are never negative and add to 1. Then \(\operatorname{tr}\rho^2 = \sum_k\lambda_k^2\) equals 1 only if one of them is 1 and the others are 0.

The third says why the pure states are the building blocks. All states together form a convex set, and the pure ones are the points that do not lie between two others. For one qubit the set is a ball, and the pure states are its surface, the [[bloch-sphere|Bloch sphere]].

## Superposition is not mixture

Adding vectors gives another pure state. Averaging projectors gives a mixed one. The two are easily confused, because in one basis they can look the same:

\[
\begin{gathered}
\ket+ = \tfrac{1}{\sqrt2}(\ket0 + \ket1) \\
\text{and}\quad \rho = \tfrac12\ketbra00 + \tfrac12\ketbra11
\end{gathered}
\]

both give 0 and 1 with equal probability. The basis \(\ket\pm\) separates them. The first always gives \(+\), the second only half the time.

## A worked example

Two qubits are in the pure state

\[
\ket\Psi = \cos\theta\,\ket{00} + \sin\theta\,\ket{11} .
\]

What is the state of the first one? A measurement of the second in the basis \(\ket0, \ket1\) would leave the first in \(\ket0\) with probability \(\cos^2\theta\) and in \(\ket1\) with probability \(\sin^2\theta\). Nothing done to the second qubit can be noticed at the first, so this mixture already describes it:

\[
\begin{aligned}
\rho_1 &= \begin{pmatrix} \cos^2\theta & 0 \\ 0 & \sin^2\theta \end{pmatrix}, \\
\operatorname{tr}\rho_1^2 &= 1 - \tfrac12\sin^2 2\theta .
\end{aligned}
\]

- At \(\theta = 0\) the purity is 1. The state is \(\ket{00}\), a product, and each qubit has a pure state of its own.
- At \(\theta = 30°\) it is \(\tfrac58\).
- At \(\theta = 45°\) it is \(\tfrac12\), the smallest value for a qubit.

The pair is in a pure state throughout. Everything is known about the whole, and still not everything about the part. Schrödinger called this the characteristic trait of quantum mechanics in 1935. It works in the other direction too: a system in a pure state cannot be entangled, or correlated in any way, with anything else.

## In the laboratory

No real state is exactly pure, since a little noise is always present. Purity is reached by cooling a system into its ground state, by measuring it and keeping the result, or by optical pumping. How close one has come is checked by asking the one question whose answer should be certain. The rate at which a pure state becomes mixed through contact with the surroundings is what [[decoherence|decoherence]] describes.

## Where it leads

States that are not pure are treated under [[mixed-states|mixed states]]. Each of them is part of a pure state of some larger system, its [[purification|purification]].

The chapter [Mixed States](/education/information/05-mixed-states.html) of Quantum Information compares the two kinds.
