## What does a minus sign do?

All electrons are alike. No mark distinguishes one from another, so a state of two electrons must describe the same situation when the two are exchanged. The same situation does not mean the same vector. A state may change by a phase, and exchanging twice must bring it back, so in three dimensions the phase is \(+1\) or \(-1\).

Nature uses both. Particles with the plus sign are [[bosons|bosons]], those with the minus sign fermions. Electrons, protons, neutrons and quarks are fermions, so almost everything that we call matter is made of them. That matter takes up space, and that chemistry exists, can be traced back to this sign.

## Writing it down

Let two fermions occupy the states \(a\) and \(b\). Neither "the first in \(a\), the second in \(b\)" nor the opposite is acceptable, as each would distinguish them. The combination with the right sign is

\[
\Psi(1, 2) = \frac{a(1)\,b(2) - b(1)\,a(2)}{\sqrt2} .
\]

Exchanging 1 and 2 gives \(-\Psi\). For \(a = b\) the two terms cancel and nothing remains. Two fermions cannot be in the same state. This is the [[pauli-exclusion-principle|Pauli exclusion principle]].

The expression is a determinant of a table with two rows and two columns. For \(N\) particles in \(N\) states one takes the determinant of the \(N \times N\) table, called a Slater determinant. A determinant changes its sign when two rows are exchanged and vanishes when two columns are equal, which is just what is needed.

Often it is easier not to number the particles at all. One uses operators that create a particle in a given state, \(c_a^\dagger\) and \(c_b^\dagger\), and puts the sign into their rule:

\[
c_a^\dagger c_b^\dagger = -\,c_b^\dagger c_a^\dagger .
\]

With \(a = b\) it says \((c_a^\dagger)^2 = 0\): nothing can be put into a full state.

## A worked example

The sign has effects even when no forces act. Put two particles into a box of length 1, in its two lowest states. How far apart are they, on average?

If the particles were distinguishable, the mean square distance would be

\[
\langle x^2\rangle_1 + \langle x^2\rangle_2 - 2\langle x\rangle_1\langle x\rangle_2 .
\]

For the [[particle-in-a-box|box]], \(\langle x\rangle = \tfrac12\) in both states and \(\langle x^2\rangle_n = \tfrac13 - \tfrac{1}{2n^2\pi^2}\). This gives \(0.2827 + 0.3207 - 0.5 = 0.1033\).

For identical particles there is one more term, \(\mp2|x_{12}|^2\), where \(x_{12} = \int\psi_1\,x\,\psi_2\,dx = -16/9\pi^2 \approx -0.180\). It is \(\mp0.0649\), with the upper sign for bosons. The typical distances, the roots of the results, are

- distinguishable: 0.32
- bosons: 0.20
- fermions: 0.41

Here the spins of the two are assumed to be equal, so that they do not help to tell them apart. Fermions keep away from each other and bosons huddle together, although no force acts between them.

The same can be seen in flight. Send two identical particles into the two entrances of a [[beam-splitters|beam splitter]] at the same moment. Two photons always leave together, through the same exit. Two electrons with equal spin always leave through different exits, because leaving together would mean being in the same state.

## Which particles are fermions?

The rule is simple: particles with half-whole [[spin|spin]] are fermions. The proof, the [[spin-statistics-theorem|spin–statistics theorem]], rests on relativity.

For composite particles one counts the parts. Exchanging two atoms exchanges all their electrons, protons and neutrons, with a minus sign for each. An even number makes a boson, an odd number a fermion. Helium-4 has two electrons, two protons and two neutrons, six in all, and is a boson. Helium-3 has one neutron less and is a fermion. The two are chemically the same. Yet liquid helium-4 becomes superfluid at 2.2 K, and helium-3 only below 0.003 K, after its atoms have formed pairs.

## Hard to simulate

On a computer the sign is a nuisance. Many methods for quantum systems treat the contributions to a result as probabilities and draw samples from them. For fermions the contributions come with both signs and nearly cancel, and the statistical error grows exponentially with the number of particles. This sign problem is one reason to build quantum computers for chemistry and materials. Qubits do not anticommute by themselves, so the signs have to be put in with [[fermion-to-qubit-mappings|suitable mappings]].

## Where it leads

Many fermions that share a container fill its states from the bottom up and form a [[fermi-gases|Fermi gas]], the first model of a metal. In a flat world, where particles can move in two dimensions only, the exchange may give phases other than \(\pm1\). Such particles are called [[anyons|anyons]].

The chapter [Indistinguishable Systems](/education/foundations/14-identical-particles.html) of Quantum Foundations derives the two kinds of particles.
