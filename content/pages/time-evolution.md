## Can the whole future be put into one operator?

The [[schrodinger-equation|Schrödinger equation]] follows one state from moment to moment. Often one wants more: what happens to every possible state between now and a later time. Because the equation is linear, the answer for all of them fits in one operator.

## The evolution operator

Let \(U(t, t_0)\) be the map that carries the state at time \(t_0\) to the state at time \(t\):

\[
\ket{\psi(t)} = U(t, t_0)\ket{\psi(t_0)} .
\]

Three properties follow from its meaning.

- **It is linear,** because the equation is. Knowing what happens to a basis is enough.
- **It is [[unitary-operators|unitary]],** because the length of every state is kept. So evolution can always be undone, by \(U^\dagger\).
- **Steps compose:** \(U(t_2, t_0) = U(t_2, t_1)\,U(t_1, t_0)\). Going from \(t_0\) to \(t_2\) is the same with or without a stop on the way.

Put into the Schrödinger equation, the operator satisfies the same equation as the states, \(i\hbar\,\partial_t U = H(t)\,U\), and starts from \(U(t_0, t_0) = I\).

## When the Hamiltonian is constant

Then only the elapsed time matters, and the solution is

\[
U(t) = e^{-iHt/\hbar} = \sum_n e^{-iE_nt/\hbar}\ketbra{E_n}{E_n} .
\]

The exponential of an operator is defined by its power series, or, as on the right, by applying the function to each energy. In the energy basis time evolution is nothing more than a set of phases, each turning at its own constant rate.

## When it changes

If \(H\) depends on time, one is tempted to write \(e^{-\frac i\hbar\int H\,dt}\). This is right if the Hamiltonians at different times commute, and in general wrong. The correct way is to cut the time into many short steps, in each of which \(H\) is nearly constant, and multiply in order:

\[
U \approx e^{-iH(t_N)\delta/\hbar} \cdots e^{-iH(t_2)\delta/\hbar}\, e^{-iH(t_1)\delta/\hbar} .
\]

Earlier times stand on the right, because they act first. The limit of ever shorter steps is called the time-ordered exponential, and the [[magnus-expansion|Magnus expansion]] and the [[dyson-series|Dyson series]] are two ways to compute it.

If \(H\) changes very slowly and its levels stay apart, there is a simple answer: a system that starts in the \(n\)-th energy state stays in the \(n\)-th. This is the [[adiabatic-theorem|adiabatic theorem]].

## A worked example

Take a qubit and two Hamiltonians, \(\tfrac12\hbar\omega X\) and \(\tfrac12\hbar\omega Z\). Switch on the first for a time \(t = \pi/2\omega\) and then the second for the same time. Since \(X^2 = Z^2 = I\), each exponential is short:

\[
\begin{aligned}
A &= e^{-i\pi X/4} = \frac{I - iX}{\sqrt2}, \\
B &= e^{-i\pi Z/4} = \frac{I - iZ}{\sqrt2} .
\end{aligned}
\]

Start in \(\ket0\). First \(X\), then \(Z\):

\[
\begin{aligned}
A\ket0 &= \frac{\ket0 - i\ket1}{\sqrt2}, \\
BA\ket0 &= \frac{e^{-i\pi/4}}{\sqrt2}\big(\ket0 + \ket1\big) .
\end{aligned}
\]

This is \(\ket+\), up to a phase. Now in the other order. \(B\) gives \(\ket0\) only a phase, so

\[
AB\ket0 = \frac{e^{-i\pi/4}}{\sqrt2}\big(\ket0 - i\ket1\big) .
\]

The two results are different states: their overlap has squared modulus \(\tfrac12\).

The tempting formula adds up the Hamiltonians and forgets the order. It gives \(e^{-i\pi(X + Z)/4}\), a rotation about the axis halfway between \(x\) and \(z\). Applied to \(\ket0\) it leads to neither state. The probability of finding \(\ket1\) afterwards would be \(\tfrac12\sin^2(\pi/2\sqrt2) \approx 0.40\), but in both real sequences it is \(\tfrac12\).

If both steps are made \(n\) times shorter and the pair is repeated \(n\) times, the order matters less and less, and the result approaches \(e^{-i\pi(X+Z)/4}\) as \(n\) grows. The error falls like \(1/n\). This is how a quantum computer imitates a Hamiltonian that is a sum of simple parts, by [[product-formulas|product formulas]].

## States or operators?

Only probabilities and averages are observed, and in \(\bra{\psi(0)} U^\dagger A\,U \ket{\psi(0)}\) the evolution can be counted with the states or with the operator. Letting \(A(t) = U^\dagger A\,U\) move and keeping the state fixed gives the [[heisenberg-picture|Heisenberg picture]]. The predictions are the same.

## Where it ends

Unitary evolution is reversible and keeps all distinctions between states. A cup of coffee that cools does not seem to be of this kind. The usual account is that the coffee is not closed: coffee and room together evolve unitarily, and the part alone obeys a different law, such as the [[lindblad-equation|Lindblad equation]]. Measurement is the other exception, and whether it is an exception at all is the [[measurement-problem|measurement problem]].

## Where it leads

Computing \(U\) for many particles is [[hamiltonian-simulation|Hamiltonian simulation]]. Choosing \(H(t)\) so that \(U\) becomes a wanted gate is [[coherent-control|coherent control]].

The [Dynamics](/education/qubit-mechanics/07-dynamics.html) chapter of Qubit Mechanics follows single qubits in time.
