## What turns when an electron spins?

In 1922 Stern and Gerlach sent a beam of silver atoms through an uneven magnetic field. Each atom is a small magnet, and one would expect the magnets to point in all directions, so that the beam spreads into a band. It split in two. The atoms behaved as if there were only two directions.

Three years later Uhlenbeck and Goudsmit explained this and several puzzles in atomic spectra with one idea: the electron has an angular momentum of its own. They called it spin. The name suggests a small ball turning about its axis, and that picture does not work. To have the right angular momentum, a ball small enough to agree with experiments would have to turn with its surface moving faster than light. As far as anyone knows, nothing turns. Spin is a property of the particle, as charge is.

## Two values in every direction

The theory of [[angular-momentum|angular momentum]] allows the values \(j = 0, \tfrac12, 1, \dots\) and gives \(2j + 1\) results for a component. Two results mean \(j = \tfrac12\). Along any axis an electron's spin is \(+\hbar/2\) or \(-\hbar/2\), and never anything else.

The operators are \(S_x = \tfrac\hbar2 X\) and so on, with the [[pauli-gates|Pauli matrices]] \(X, Y, Z\). A state is a combination of up and down,

\[
\ket\psi = \cos\frac\theta2\,\ket\uparrow + e^{i\varphi}\sin\frac\theta2\,\ket\downarrow ,
\]

and points in the direction with the angles \(\theta\) and \(\varphi\). Measured along that direction the result is certain. Every pure state of a spin one-half points somewhere, and the set of all directions is the [[bloch-sphere|Bloch sphere]].

If the spin points along one axis and is measured along another at an angle \(\theta\), it is found "up" with probability

\[
\cos^2\frac\theta2 .
\]

At \(90^\circ\) this is one half. At \(180^\circ\) it is zero, so "up" and "down" are orthogonal states, though they are opposite and not at right angles in space. This is the origin of all the half angles.

## A full turn is not enough

Rotating a spin by an angle \(\theta\) about \(z\) multiplies up by \(e^{-i\theta/2}\) and down by \(e^{i\theta/2}\). After a full turn, \(\theta = 2\pi\), both factors are \(-1\):

\[
\ket\psi \mapsto -\ket\psi .
\]

Only after two turns does the state return to itself. For a single spin the sign cannot be seen. But if the path of a neutron is split in two and the spin is turned in one of them, the interference shows it. This was done in 1975, and [[spinor-4pi-rotation|the pattern repeats after two turns]], not one.

## A worked example

A spin is also a magnet, and in a field \(B\) its two states have different energies. For an electron the difference corresponds to a frequency of 28.0 GHz for each tesla. For a proton it is 42.6 MHz, about 660 times less, because the proton is so much heavier.

How well do the magnets line up? In thermal equilibrium the difference between the shares of the two states is \(\tanh(hf/2k_BT)\). At a field of 1 T:

- An electron at room temperature, 300 K: \(hf/k_B = 1.34\) K, so the difference is \(\tanh(0.0022) \approx 0.2\,\%\).
- The same electron at 0.1 K: \(\tanh(6.7)\), which is above 99.999 %. The spin is as good as set to one state.
- A proton at 300 K: about \(3 \times 10^{-6}\).

The last number is the situation in medical imaging. Of a million protons in the body, only about three more point one way than the other. The method works because there are so many. For a quantum computer that uses electron spins the second line is the important one: cooling prepares the state.

A field oscillating at just this frequency turns the spin from up to down and back. This is [[nuclear-magnetic-resonance|magnetic resonance]], and it is how spins are controlled.

## Other spins

Protons, neutrons, neutrinos and quarks have spin \(\tfrac12\), like the electron. The photon has spin 1 and the Higgs particle spin 0. A nucleus or an atom has the spin that its parts add up to.

The value decides more than magnetism. Particles with half-whole spin are [[fermions|fermions]], and no two of them share a state. Those with whole spin are [[bosons|bosons]], which gather in one state readily. Why rotation in space and the behaviour of identical particles should be linked is explained by the [[spin-statistics-theorem|spin–statistics theorem]], and it needs relativity.

Relativity also accounts for the size of the electron's magnetism, twice what a turning charge would have. It came out of the [[dirac-equation|Dirac equation]] in 1928 without being asked for.

## Where it leads

As the simplest system with two states, a spin one-half is the model for every [[qubits|qubit]], including those that are not spins. Real spins in silicon and in [[diamond-nv-centers|diamond]] are used as qubits and as sensors. Many spins side by side, each acting on its neighbours, give magnetism, starting from the [[ising-model|Ising model]].

The chapter [Stern–Gerlach and Sequential Measurements](/education/experiments/04-stern-gerlach.html) of Quantum Experiments follows the beam through several magnets.
