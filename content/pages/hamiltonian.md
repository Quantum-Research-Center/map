## What tells a quantum system how to change?

Two systems can have the same states and still behave differently. The spin of an electron in a magnetic field and a pair of energy levels in an atom are both described by two amplitudes, but the amplitudes turn at different rates and about different directions. Something besides the state has to say which system this is. That something is one operator, the Hamiltonian \(H\).

It does two jobs. It is the [[observables|observable]] whose measured values are energies, and it is the rule by which states move in time. That one operator does both is the central fact about it.

## The generator of time evolution

Changes of a closed system are [[unitary-operators|unitary]]. Over a very short time \(dt\) such a change is close to doing nothing, and a unitary close to the identity has the form

\[
U(dt) = I - \frac{i}{\hbar} H\,dt, \qquad H^\dagger = H .
\]

The constant \(\hbar\) gives \(H\) the units of energy. Applying this small step to \(\ket{\psi(t)}\) and dividing by \(dt\) gives the [[schrodinger-equation|Schrödinger equation]],

\[
i\hbar\,\frac{d}{dt}\ket{\psi(t)} = H\ket{\psi(t)} .
\]

If \(H\) does not itself depend on time, the small steps add up to

\[
U(t) = e^{-iHt/\hbar} .
\]

So far \(H\) is only some Hermitian operator. Calling it the energy is a physical statement: the quantity that stays constant because the laws do not change with time is, in classical mechanics as here, the energy.

## Allowed energies and stationary states

Because \(H\) is Hermitian, it has real eigenvalues and, in finite dimension, an orthonormal basis of eigenvectors: \(H\ket{E_n} = E_n\ket{E_n}\). The \(E_n\) are the values an energy measurement can return. In time, an eigenvector only gains a phase,

\[
\ket{E_n} \mapsto e^{-iE_nt/\hbar}\ket{E_n},
\]

and a phase on the whole state changes no probability. Nothing about the system changes, which is why these are called [[stationary-states|stationary states]].

Any other state is a superposition of them, and evolves by turning each part at its own rate:

\[
\ket{\psi(t)} = \sum_n c_n\, e^{-iE_nt/\hbar}\ket{E_n} .
\]

Two consequences can be read off:

- **Energy is conserved.** The probabilities \(|c_n|^2\) of the energies do not depend on time, because each \(c_n\) changes only by a phase.
- **Only differences matter.** What can be observed depends on the relative phases, which turn at the rates \((E_m - E_n)/\hbar\). Adding a constant to \(H\) shifts every energy and changes no prediction.

To solve the motion of a system is therefore to find the eigenvalues and eigenvectors of its Hamiltonian.

## Where a Hamiltonian comes from

No theorem supplies \(H\). It is the point at which the physics of a particular system enters, and it is tested by experiment.

- **A particle:** kinetic plus potential energy, \(H = p^2/2m + V(x)\), carried over from classical mechanics with position and momentum as operators.
- **A spin in a magnetic field:** \(H = -\gamma\,\mathbf B\cdot\mathbf S\), where \(\gamma\) is a constant of the particle.
- **Two systems together:** \(H = H_1 \otimes I + I \otimes H_2 + H_{\text{int}}\). Without the last term each evolves on its own and a product state stays a product. Entanglement between them can only be created by the interaction.
- **Many particles or spins:** a sum of terms that each involve a few neighbours, as in the [[ising-model|Ising model]].

For a particle, energies have a lowest value but usually no highest one, and \(H\) is then an unbounded operator, defined only on some of the states. The formula for \(U(t)\) survives, provided \(H\) is self-adjoint and not merely symmetric.

## A worked example

Take two states \(\ket0\) and \(\ket1\) and, with a unit of energy \(\varepsilon\),

\[
H = \varepsilon\begin{pmatrix} 3 & 4 \\ 4 & -3 \end{pmatrix} .
\]

The diagonal holds the average energies of \(\ket0\) and \(\ket1\); the off-diagonal 4 lets one turn into the other. The trace is 0 and the determinant is \(-25\varepsilon^2\), so the energies are \(\pm5\varepsilon\), with eigenvectors

\[
\begin{aligned}
\ket{E_+} &= \frac{2\ket0 + \ket1}{\sqrt5}, \\
\ket{E_-} &= \frac{\ket0 - 2\ket1}{\sqrt5} .
\end{aligned}
\]

Start in \(\ket0 = (2\ket{E_+} + \ket{E_-})/\sqrt5\). An energy measurement gives \(5\varepsilon\) with probability \(\tfrac45\) and \(-5\varepsilon\) with probability \(\tfrac15\). The average is \(3\varepsilon\), the first diagonal entry, although \(3\varepsilon\) itself is never the result.

For the motion, \(H^2 = 25\varepsilon^2 I\) makes the exponential series collapse to

\[
U(t) = \cos\!\frac{5\varepsilon t}{\hbar}\, I - i \sin\!\frac{5\varepsilon t}{\hbar}\,\frac{H}{5\varepsilon} .
\]

The probability of finding \(\ket1\) at time \(t\) is

\[
|\bra1 U(t) \ket0|^2 = \tfrac{16}{25}\,\sin^2\!\frac{5\varepsilon t}{\hbar} .
\]

It rises to 0.64 and returns to zero, over and over, with period \(\pi\hbar/5\varepsilon\). That is \(2\pi\hbar\) divided by the difference \(10\varepsilon\) of the two energies, as the rule about differences requires. The system never passes completely to \(\ket1\), because \(\ket0\) and \(\ket1\) have different average energies and the average is conserved.

## Where it leads

The lowest energy and its eigenvector, the ground state, describe a system that has been cooled as far as possible. The [[variational-principle|variational principle]] bounds that energy from above, the [[spectral-gap|spectral gap]] measures the distance to the next one, and [[thermal-states|thermal states]] weigh all the energies at a given temperature.

Working out \(e^{-iHt/\hbar}\) for many particles is hard for ordinary computers, because the matrix doubles in size with every added spin. [[hamiltonian-simulation|Hamiltonian simulation]] lets a quantum computer imitate the evolution instead, and [[hamiltonian-learning|Hamiltonian learning]] runs the question backwards: from observed behaviour, find \(H\).

The [Dynamics](/education/qubit-mechanics/07-dynamics.html) chapter of Qubit Mechanics works through the evolution of a single qubit.
