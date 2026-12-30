## Why does one problem appear everywhere?

Pull anything a little away from a stable resting place and it is drawn back, with a force that is proportional to the distance as long as the distance is small. A weight on a spring, an atom in a crystal, the charge in an electric circuit and each colour of light in a cavity all obey this law. So the quantum version of this one problem, solved once, applies to all of them.

## The problem

For a mass \(m\) that would swing with the angular frequency \(\omega\), the [[hamiltonian|Hamiltonian]] is

\[
H = \frac{p^2}{2m} + \tfrac12 m\omega^2x^2, \qquad [x, p] = i\hbar .
\]

The natural length is \(\sqrt{\hbar/m\omega}\). Measured in it, position and momentum combine into one operator

\[
a = \sqrt{\frac{m\omega}{2\hbar}}\,\Big(x + \frac{ip}{m\omega}\Big)
\]

and its adjoint \(a^\dagger\). Multiplying out, with care for the order, gives

\[
[a, a^\dagger] = 1, \qquad H = \hbar\omega\big(a^\dagger a + \tfrac12\big) .
\]

## A ladder of energies

The [[commutators|commutator]] alone now yields all the energies. From \([a, a^\dagger] = 1\) follows \([H, a] = -\hbar\omega\,a\). If \(\ket E\) has energy \(E\), then

\[
\begin{aligned}
H\,a\ket E &= \big(aH - \hbar\omega\,a\big)\ket E \\
&= (E - \hbar\omega)\,a\ket E .
\end{aligned}
\]

So \(a\) takes the system down by one step \(\hbar\omega\), and \(a^\dagger\) takes it up by one.

The way down must end. The average of \(a^\dagger a\) is the squared length of \(a\ket\psi\) and cannot be negative, so no energy lies below \(\tfrac12\hbar\omega\). The only escape is a state with \(a\ket0 = 0\), from which no further step leads down. Its energy is exactly \(\tfrac12\hbar\omega\), and the others stand above it:

\[
E_n = \hbar\omega\big(n + \tfrac12\big), \qquad n = 0, 1, 2, \dots
\]

The levels are equally spaced. With states of length one, the steps are

\[
\begin{aligned}
a\ket n &= \sqrt n\,\ket{n-1}, \\
a^\dagger\ket n &= \sqrt{n+1}\,\ket{n+1} .
\end{aligned}
\]

## The lowest state is not at rest

A classical pendulum can hang still with energy zero. The quantum oscillator cannot. To rest at the bottom it would need a definite position and a definite momentum, which the [[uncertainty-relations|uncertainty relation]] forbids. The lowest state is a bell curve of width

\[
\Delta x = \sqrt{\frac{\hbar}{2m\omega}} ,
\]

and has the smallest product of uncertainties, \(\Delta x\,\Delta p = \hbar/2\). Its energy \(\tfrac12\hbar\omega\) is called the zero-point energy. It is half kinetic and half potential.

## A worked example

A single calcium ion, of mass 40 atomic units, sits in a trap in which it swings at 1 MHz, so \(\omega = 2\pi \times 10^6\) per second.

- The width of the lowest state is \(\Delta x \approx 11\) nm, more than ten times smaller than the wavelength of the light used to observe it.
- One step of the ladder is \(\hbar\omega \approx 4.1 \times 10^{-9}\) eV, which corresponds to a temperature \(\hbar\omega/k_B \approx 48\) µK.
- At room temperature the ion would be about 6 million steps up. To reach the lowest state it has to be cooled below about 50 µK, which [[sideband-cooling|sideband cooling]] achieves by taking away one step at a time.

Now start in \((\ket0 + \ket1)/\sqrt2\). Only the matrix element of \(x\) between neighbouring states is not zero, and \(\bra0x\ket1 = \Delta x\), so the average position is

\[
\langle x \rangle(t) = \Delta x\,\cos\omega t .
\]

It swings at the classical frequency. Because all steps are equal, this is true for every state: the average position of an oscillator always moves as the classical one does. In a single energy state it does not move at all. The states that look most like a swinging pendulum are certain superpositions of many levels, the [[coherent-states|coherent states]].

## Particles of light

Each mode of the electromagnetic field obeys the same equations. There \(n\) counts the [[photons|photons]], \(a^\dagger\) adds one and \(a\) removes one. Equal steps mean that each photon of a mode brings the same energy \(\hbar\omega\), whatever number is there already. Vibrations of a crystal give phonons in the same way. That a field is a set of oscillators, and particles are their steps, is the starting point of [[quantum-fields|quantum field theory]].

Equal steps have a disadvantage. A pulse that drives \(\ket0\) to \(\ket1\) also drives \(\ket1\) to \(\ket2\), so a perfect oscillator makes a poor qubit. A [[superconducting-qubits|superconducting qubit]] is a circuit whose steps have been made deliberately unequal.

## Where it leads

The operators \(a\) and \(a^\dagger\) reappear for every kind of boson as [[creation-and-annihilation-operators|creation and annihilation operators]]. Small deviations from the perfect oscillator are the standard exercise of [[perturbation-theory|perturbation theory]].
