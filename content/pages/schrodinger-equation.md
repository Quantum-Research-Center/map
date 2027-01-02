## If you know the state now, what is it later?

Newton's law answers this question for a planet: from position and velocity now, it gives position and velocity at every later time. For a quantum system the present is described by a [[state-vectors|state vector]], and the law that carries it forward is the Schrödinger equation.

## The equation

\[
i\hbar\,\frac{d}{dt}\ket{\psi(t)} = H\ket{\psi(t)} .
\]

On the left is the rate at which the state changes. On the right the [[hamiltonian|Hamiltonian]] \(H\), the operator for the energy, acts on the state as it is now. The constant \(\hbar\) converts between energy and frequency.

Each feature of the equation says something.

- **It is of first order in time.** The state now fixes the state later; no separate velocity is needed. The future is determined as strictly as in classical mechanics, and chance enters only with measurement.
- **It is linear.** If \(\ket{\psi_1(t)}\) and \(\ket{\psi_2(t)}\) are solutions, so is every combination of them with fixed coefficients. Each part of a [[superposition|superposition]] evolves as if the others were not there.
- **It is complex.** The factor \(i\) is what keeps the length of the state fixed.

The last point takes one line. Since \(H^\dagger = H\),

\[
\frac{d}{dt}\braket{\psi}{\psi} = \frac{i}{\hbar}\bra\psi H \ket\psi - \frac{i}{\hbar}\bra\psi H \ket\psi = 0 .
\]

The probabilities add to 1 at every time if they do at one. Without the \(i\) the two terms would add instead of cancel, and the state would grow or shrink.

## Solving it

If \(H\) does not depend on time, first find its eigenvectors, \(H\ket{E_n} = E_n\ket{E_n}\). For each of them the equation is one about a number, with the solution \(e^{-iE_nt/\hbar}\). Linearity then gives every other solution:

\[
\begin{aligned}
\ket{\psi(t)} &= \sum_n c_n\, e^{-iE_nt/\hbar}\ket{E_n}, \\
c_n &= \braket{E_n}{\psi(0)} .
\end{aligned}
\]

So there are three steps: expand the initial state in the energy basis, turn each phase, and add up again. The eigenvalue problem \(H\ket E = E\ket E\) is often called the time-independent Schrödinger equation. It holds only for the [[stationary-states|stationary states]], while the equation above holds for all.

If \(H\) changes with time, this recipe fails, because the eigenvectors themselves change. The equation remains valid, but solving it usually takes approximation or a computer.

## In space

For a particle of mass \(m\) in a potential \(V(x)\), the state is a [[wavefunction|wavefunction]] \(\psi(x, t)\) and the momentum operator is \(-i\hbar\,\partial/\partial x\). The equation becomes

\[
i\hbar\,\frac{\partial\psi}{\partial t} = -\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2} + V(x)\,\psi .
\]

Without a potential, the wave \(e^{i(kx - \omega t)}\) is a solution if \(\hbar\omega = \hbar^2k^2/2m\). With \(E = \hbar\omega\) and \(p = \hbar k\) this is the classical relation \(E = p^2/2m\). Waves of different \(k\) move at different speeds, so a localised packet spreads out.

Schrödinger published it in 1926, after first testing its time-independent form on the hydrogen atom. No derivation from older physics leads to it by necessity. It is accepted because its consequences are found in experiments.

## A worked example

A particle is confined between walls at \(x = 0\) and \(x = L\). Between them \(V = 0\), and \(\psi\) must vanish at the walls. The energy eigenfunctions are the waves that fit,

\[
\begin{aligned}
\phi_n(x) &= \sqrt{\tfrac2L}\,\sin\frac{n\pi x}{L}, \\
E_n &= n^2 E_1, \quad E_1 = \frac{\pi^2\hbar^2}{2mL^2} .
\end{aligned}
\]

Start in the equal superposition of the lowest two, \(\psi(x, 0) = (\phi_1 + \phi_2)/\sqrt2\). Turning the phases gives

\[
\psi(x, t) = \tfrac1{\sqrt2}\big(e^{-iE_1t/\hbar}\phi_1 + e^{-4iE_1t/\hbar}\phi_2\big),
\]

and the probability density is

\[
|\psi|^2 = \tfrac12\phi_1^2 + \tfrac12\phi_2^2 + \phi_1\phi_2\cos\frac{3E_1t}{\hbar} .
\]

The first two terms stand still. The third oscillates at a rate set by the difference \(E_2 - E_1 = 3E_1\). In the left half of the box \(\phi_1\phi_2\) is positive and in the right half negative, so the particle is more likely on the left at first and on the right half a period later.

How much more likely? The integral of \(\phi_1\phi_2\) over the left half is \(4/3\pi \approx 0.424\), so the probability of finding the particle there is

\[
P_{\text{left}}(t) = \tfrac12 + \tfrac4{3\pi}\cos\frac{3E_1t}{\hbar},
\]

which swings between 0.924 and 0.076. For an electron in a box one nanometre wide, \(E_1 \approx 0.376\) eV, and a full swing takes \(2\pi\hbar/3E_1 \approx 3.7\) femtoseconds.

Either state alone would never move. All motion in quantum mechanics is of this kind: relative phases turning between states of different energy.

## Where it holds

The equation describes a closed system that is not being measured. For a system in contact with its surroundings, the same law holds for the two together, and the part alone follows a different equation, the [[lindblad-equation|Lindblad equation]] in the simplest case. For fast particles, \(p^2/2m\) must be replaced. The general form \(i\hbar\,d\ket\psi/dt = H\ket\psi\) survives in relativistic quantum theory with another \(H\).

## Where it leads

Collecting the solutions for all initial states in one operator gives [[time-evolution|time evolution]]. The problems that can be solved exactly, the [[particle-in-a-box|particle in a box]], the [[quantum-harmonic-oscillator|harmonic oscillator]] and the [[hydrogen-atom|hydrogen atom]], are the starting point for the rest, and [[perturbation-theory|perturbation theory]] reaches from them to problems nearby.

The [Dynamics](/education/qubit-mechanics/07-dynamics.html) chapter of Qubit Mechanics solves the equation for a single qubit.
