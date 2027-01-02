## What does a field do between two moments?

A thrown ball takes one path. An electron going from a source to a screen takes none in particular. Feynman showed in 1948 that its amplitude can be found by adding up a contribution from every path, sensible or not. This is the [[path-integrals|path integral]].

A field can be treated in the same way. Instead of the positions of a particle at all times, one adds up all the shapes that the field could have, at every point of space and at every moment. This turns a classical field theory into a quantum theory, and today it is the usual starting point of particle physics.

## The recipe

A classical field theory is fixed by its action \(S\), a number that can be computed for every history \(\phi(x, t)\) of the field. The classical motion is the history for which \(S\) is stationary. The quantum theory uses all histories. Each contributes an arrow of length one with an angle given by its action, and the average of a product of fields is

\[
\langle\phi(x)\phi(y)\rangle = \frac{\int\!\mathcal D\phi\;\phi(x)\phi(y)\,e^{iS[\phi]/\hbar}}{\int\!\mathcal D\phi\;e^{iS[\phi]/\hbar}} .
\]

The sign \(\int\!\mathcal D\phi\) means a sum over all histories.

For large actions, neighbouring histories have very different angles and cancel. Only near the stationary one do the arrows agree. So the classical field equations come out of the sum when \(\hbar\) is small, and they need not be put in.

No operators appear. For [[canonical-quantization|canonical quantization]] one picks out a time and asks for commutators at that time, which hides the symmetry of relativity. The action treats space and time alike, and the symmetry stays in view.

## A worked example

What does such a sum look like? Take a "field" at a single point, just one number \(\phi\), and let the exponent be real:

\[
Z(g) = \int_{-\infty}^{\infty}\frac{d\phi}{\sqrt{2\pi}}\;e^{-\phi^2/2 \,-\, g\phi^4} .
\]

The first term in the exponent is a free field, the second lets it act on itself. For \(g = 0\) the result is 1. For small \(g\), expand in powers of \(g\). The averages of \(\phi^4\) and \(\phi^8\) with the bell curve are 3 and 105, the numbers of ways to join 4 or 8 points in pairs. Then

\[
\begin{aligned}
Z = 1 &- 3g + \tfrac{105}{2}g^2 \\
&- \tfrac{10395}{6}g^3 + \dots
\end{aligned}
\]

For \(g = 0.01\) the exact value is 0.97405.

- With one correction: 0.9700.
- With two: 0.9753.
- With three: 0.9735.
- With six: 0.9743.

Each way of joining the points in pairs is a [[feynman-diagrams|Feynman diagram]]. The rest of the method consists of this, with points in space and time instead of numbers.

Going on does not help for ever. The corrections shrink up to about the seventh and then grow. After twelve the sum is at 0.9757, worse than after three. The number of diagrams increases faster than the powers of \(g\) decrease. In real field theories this seems to be the same: the series is excellent at the beginning and does not converge. What it misses, such as [[instantons|instantons]], must be found in other ways.

## Turning time into a fourth direction

If time is replaced by an imaginary number, \(t = -i\tau\), the arrows become ordinary positive weights:

\[
e^{iS/\hbar} \;\to\; e^{-S_E/\hbar} .
\]

This is the form of the [[thermal-states|Boltzmann factor]] in statistical physics. So a quantum field in three dimensions of space corresponds to a classical system in thermal equilibrium in four. The two subjects exchange methods freely. A phase transition in a magnet and the [[renormalization|renormalization]] of a field theory are the same mathematics. Under what conditions one can go back to real time is the content of the [[osterwalder-schrader|Osterwalder–Schrader theorem]].

Positive weights can also be put on a computer. In [[lattice-qcd|lattice QCD]] space and time become a grid. One with \(32^3 \times 64\) points has 2 million points, and with four links at each and eight numbers for each link, the integral has 67 million variables. No one evaluates it directly. The computer draws random field shapes according to their weight and averages over them. In 2008 the masses of the proton and other light particles were computed in this way from three input numbers, in agreement with experiment.

When the weights are not positive, as for dense nuclear matter or for motion in real time, the contributions cancel and the method fails. This sign problem is one reason for the interest in [[quantum-simulation-of-gauge-theories|quantum simulation of gauge theories]].

## Fields with too many names

In electromagnetism, and in the theories of the other forces, many different fields describe the same physical situation. This is [[gauge-symmetry|gauge symmetry]]. A sum over all fields counts each situation infinitely often. Faddeev and Popov found in 1967 how to divide out the surplus. For the strong force their method introduces helper fields called ghosts, which appear in the calculation and never in a detector.

## What is not settled

The sum over all histories is a definite mathematical object for one particle in imaginary time and for some fields in fewer dimensions. For the theories of nature in four dimensions no complete definition exists. A proof that one exists for Yang–Mills theory, the theory of the strong force without quarks, with a gap above the vacuum, is one of the Millennium Prize Problems.

## Where it leads

Defining the theory on a grid from the beginning is [[lattice-gauge-theory|lattice gauge theory]]. If one sums over the surfaces that a string sweeps out instead of over paths, one arrives at [[string-theory|string theory]]. In [[chern-simons-theory|Chern–Simons theory]] the integral depends only on how loops are knotted.

The chapter [Probability Amplitudes and Interference](/education/computing/03-amplitudes-interference.html) of Quantum Computing explains the rule of adding arrows over paths.
