## Why does slow mean safe?

Carry a full glass of water across a room. If you walk slowly, the water stays level. If you jerk, it spills. What counts as slow depends on the glass: the water sloshes at a frequency of its own, and your movements must be gentle compared with that.

A quantum system behaves in the same way. If its surroundings change slowly, a system in its lowest state remains in the lowest state, even if that state becomes something quite different on the way. Born and Fock proved this in 1928.

## The statement

Let the [[hamiltonian|Hamiltonian]] \(H(t)\) change with time. At each moment it has [[eigenvalues-and-eigenvectors|eigenstates]], and we follow one of them, \(\ket{n(t)}\) with the energy \(E_n(t)\). The theorem says that a system starting in \(\ket{n(0)}\) ends close to \(\ket{n(T)}\), if two conditions hold: its energy stays separated from all others by a gap, and the change is slow enough.

Slow is measured against the gap \(\Delta\). As a rule of thumb, for every other level \(m\),

\[
\frac{\hbar\,|\bra m\dot H\ket n|}{\Delta^2} \ll 1 .
\]

The gap appears squared. A gap of half the size requires a passage four times as slow.

The state does acquire a phase. One part of it comes from the energy, added up over time. If the Hamiltonian returns to its starting point, another part depends only on the path it took and not on the speed. This is the [[berry-phase|Berry phase]].

## Why it works

When the Hamiltonian changes a little, the old state is no longer quite an eigenstate, and a small amplitude goes to the other levels. But this amplitude turns against the main one with the frequency \(\Delta/\hbar\). The contribution of one moment has the opposite sign to that of a moment half a turn later. In a slow change the contributions nearly cancel. In a sudden one there is no time for that, and the state stays as it was while the levels change under it. This opposite limit is the [[sudden-approximation|sudden approximation]].

## A worked example

Two levels approach each other, come as close as \(\Delta\), and separate again. The energy difference that they would have without any coupling changes at the constant rate \(v\). This case can be solved exactly. The probability of jumping to the other level is

\[
P = \exp\!\Big(\!-\frac{\pi\Delta^2}{2\hbar v}\Big) ,
\]

the formula of [[landau-zener-transitions|Landau and Zener]] from 1932. Take a superconducting qubit with \(\Delta/h = 10\) MHz, swept over a range of 1 GHz in the time \(T\):

- \(T = 1\) µs: \(P = 37\,\%\).
- \(T = 5\) µs: \(P = 0.7\,\%\).
- \(T = 10\) µs: \(P = 0.005\,\%\).

With half the gap, the last sweep would fail in 8.5 % of all cases, and to do as well as before it would have to take 40 µs.

The error falls very quickly once the sweep is slow enough. Both ends of the scale are useful. A slow sweep moves the system reliably from one state to another, and it does not matter much exactly how it is done. A fast one jumps across the gap as if it were not there.

## Computing by slow change

The theorem can be used to solve problems. Choose a Hamiltonian whose lowest state is easy to prepare, and another whose lowest state encodes the answer. Then change the first slowly into the second:

\[
H(s) = (1-s)\,H_{\rm easy} + s\,H_{\rm problem} ,
\]

with \(s\) going from 0 to 1. This is [[adiabatic-quantum-computing|adiabatic quantum computing]], and it is as powerful as the circuit model.

The difficulty lies in the gap. For hard problems it can become very small somewhere on the way, in the worst cases exponentially small in the size of the problem, and then the required time is exponentially long. In general one does not know in advance where the narrow place is or how narrow it gets. Machines for [[quantum-annealing|quantum annealing]] follow the same plan without a guarantee of slowness, and take the best of many runs.

## Other uses

- **Molecules.** Nuclei are heavy and slow, electrons light and fast. The electrons stay in their lowest state while the nuclei move, which is the [[bornoppenheimer-approximation|Born–Oppenheimer approximation]].
- **Atoms.** With two laser pulses in the right order, an atom can be brought from one state to another without ever being in the short-lived state between them. This is [[stimulated-raman-adiabatic-passage|STIRAP]].
- **Pumping charge.** Slowly turning the parameters of a crystal through one cycle moves a whole number of electrons across it, the [[thouless-pump|Thouless pump]].

Slowness has a price, because noise acts during the whole time. In practice one looks for a middle way, or adds an extra field that cancels the unwanted jumps. Such methods are called [[shortcuts-to-adiabaticity|shortcuts to adiabaticity]].

## Where it leads

Whether a gap stays open or closes also decides when two phases of matter are the same. If one ground state can be changed slowly into another without the gap closing, they belong to one phase. Where it must close, there is a [[quantum-phase-transitions|quantum phase transition]].

The chapter [Dynamics](/education/qubit-mechanics/07-dynamics.html) of Qubit Mechanics treats the evolution of a qubit from the start.
