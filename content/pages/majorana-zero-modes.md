## Can half an electron be put at each end of a wire?

In 1937 Majorana asked whether a particle could be its own antiparticle. No such elementary particle has been identified so far. But something with the same mathematics may appear in certain superconductors. There, an electron state can be split into two halves that sit at opposite ends of a wire. A qubit stored in this way would be hard to disturb, because whatever happens at one end sees only half of it.

## Halves of a fermion

A place that can hold one [[fermions|fermion]] is described by an operator \(c\) that empties it and \(c^\dagger\) that fills it. One can always write

\[
c = \tfrac12(\gamma_1 + i\gamma_2) ,
\]

with \(\gamma_1 = c + c^\dagger\) and \(\gamma_2 = -i(c - c^\dagger)\). Both are Hermitian, have the square 1 and anticommute. They are called Majorana operators. This is only algebra, like writing a complex number with its real and imaginary parts. Normally the two halves are in the same place, and nothing is gained.

In a superconductor the difference between a filled and an empty state is blurred, because pairs can be taken from or given to the common state. Then \(c\) and \(c^\dagger\) occur together, and there is a chance that the halves separate.

## A chain that does it

Kitaev described the simplest case in 2001. Take a row of places for electrons with one spin direction only. Electrons can hop to the neighbouring place with strength \(t\), and neighbouring pairs can be created or absorbed with strength \(\Delta\). Write each place \(j\) as two halves \(a_j\) and \(b_j\).

There are two ways to join the halves.

- Each \(a_j\) with the \(b_j\) of the same place. This is an ordinary wire.
- Each \(b_j\) with the \(a_{j+1}\) of the next place. This happens for \(t = \Delta\).

In the second case the chain has a gap in its interior. But at the left end \(a_1\) has no partner, and at the right end \(b_N\) has none. These two do not appear in the energy at all. Together they form one fermion state that belongs to both ends. Filling it costs nothing, so the chain has two ground states, which differ in whether the number of electrons is even or odd.

## A worked example

Two places are enough to see this. For an even number of electrons the states are \(\ket{00}\) and \(\ket{11}\), and they are joined by the pairing. For an odd number they are \(\ket{10}\) and \(\ket{01}\), joined by hopping:

\[
\begin{aligned}
H_\mathrm{even} &= \begin{pmatrix} 0 & \Delta \\ \Delta & 0 \end{pmatrix}, \\
H_\mathrm{odd} &= \begin{pmatrix} 0 & -t \\ -t & 0 \end{pmatrix} .
\end{aligned}
\]

The energies are \(\pm\Delta\) and \(\pm t\). The two lowest states, one even and one odd, have the same energy exactly if \(t = \Delta\). At this point the halves are separate, one on each place.

With only two places this needs exact tuning, and any deviation of \(t\) from \(\Delta\) splits the energies directly. In a long chain it is different. The ends feel each other only through the gapped interior, and the splitting falls as \(e^{-L/\xi}\), where \(\xi\) is a length set by the gap. If the wire is ten times longer than \(\xi\), the factor is \(e^{-10} \approx 5 \times 10^{-5}\). The equality then holds over a whole range of parameters. This is what is meant by topological protection.

Pairs of quantum dots tuned to the special point were reported in 2023. As they lack the protection, they are called poor man's Majoranas.

## A qubit made of ends

The parity of the electron number cannot change in a closed system, so one wire is not enough for a qubit. With two wires there are four ends, and for a fixed total parity two states remain: both wires even, or both odd. A disturbance at one end cannot distinguish them.

If the ends are moved around each other, the state changes in a way that depends only on the order of the exchanges and not on the details of the path. These exchanges are a kind of computation that is exact by nature. They are not enough for every algorithm. They give only [[majorana-braiding-clifford|Clifford gates]], and one further gate has to be done in the usual, unprotected way.

The protection has a gap as well. A stray electron that enters the wire changes the parity, and with it the qubit. How often this happens decides how good the qubit would be.

## Have they been seen?

Electrons with one spin direction and the right kind of pairing do not occur in simple materials. In 2010 two groups proposed a recipe: a thin [[majorana-nanowires|semiconductor wire]] with strong [[spin-orbit-coupling|spin–orbit coupling]], a superconductor beside it, and a magnetic field along it.

The first sign to look for is a peak in the conductance at zero voltage, at the end of the wire. Such peaks have been seen since 2012. But disorder can produce states that look the same without being separated halves. A prominent paper of 2018 that claimed the exact height expected for Majoranas was withdrawn in 2021, after others had examined the data. In 2025 Microsoft reported that it can read the parity in such a device quickly. The journal added a note that this is not evidence for Majorana modes.

So the mathematics is settled, and the devices are improving, but separated Majorana modes in a wire have not been demonstrated beyond doubt. The decisive test would be to exchange them and see the state change.

## Where it leads

[[topological-qubits|Topological qubits]] would use these states, and other [[anyons|anyons]] could do more. The change from the ordinary to the topological wire is an example of phases that differ without any visible order, as in [[topological-insulators|topological insulators]]. The model itself has a place of its own, the [[kitaev-chain|Kitaev chain]].

The chapter [Topological Approaches](/education/hardware/15-topological-approaches.html) of Quantum Hardware compares the proposals.
