## Does the state move, or the question?

Sit in a train and look at a tree. You may say that the train passes the tree, or that the tree passes the train. What you see through the window at each moment is the same.

Quantum mechanics has the same freedom. Usually the state changes with time and the observables stay as they are. One may also keep the state fixed and let the observables change. All predictions agree, and some questions become much easier. This second way is the older one: Heisenberg found it in 1925, a few months before Schrödinger's equation.

## Moving the time dependence

A state changes by a [[unitary-operators|unitary operator]], \(\ket{\psi(t)} = U(t)\ket\psi\), as described under [[time-evolution|time evolution]]. The average of an observable \(A\) at time \(t\) is

\[
\begin{aligned}
\langle A\rangle_t &= \bra\psi U^\dagger(t)\,A\,U(t)\ket\psi \\
&= \bra\psi A(t)\ket\psi .
\end{aligned}
\]

It is one number, read in two ways. In the first line the bracket is split so that \(U\) belongs to the state, which is the [[schrodinger-picture|Schrödinger picture]]. In the second it belongs to the observable:

\[
A(t) = U^\dagger(t)\,A\,U(t) .
\]

That is the Heisenberg picture. The operator \(A(t)\) stands for "the quantity \(A\), measured at time \(t\)".

## The equation of motion

Differentiating gives the [[heisenberg-equation-of-motion|Heisenberg equation]]:

\[
\frac{dA}{dt} = \frac i\hbar\,[H, A] .
\]

The [[commutators|commutator]] with the energy says how fast a quantity changes. If it is zero, the quantity never changes. So a conserved quantity is simply one that commutes with the [[hamiltonian|Hamiltonian]], whatever the state may be.

For a particle in a potential \(V(x)\) the equation gives

\[
\begin{aligned}
\frac{dx}{dt} &= \frac pm, \\
\frac{dp}{dt} &= -V'(x) .
\end{aligned}
\]

These are Newton's equations, with operators in place of numbers. The resemblance is no accident. In classical mechanics the Poisson bracket plays the part that the commutator plays here.

## A worked example: a spin

Let a [[spin|spin]] precess in a magnetic field along \(z\), with \(H = \tfrac12\hbar\omega Z\). From the [[pauli-gates|Pauli matrices]], \([Z, X] = 2iY\) and \([Z, Y] = -2iX\), so

\[
\frac{dX}{dt} = -\omega Y, \qquad \frac{dY}{dt} = \omega X ,
\]

and \(Z\) does not change. The solution is a rotation,

\[
X(t) = X\cos\omega t - Y\sin\omega t .
\]

This one line holds for every initial state. If the spin starts along \(x\), then \(\langle X\rangle = 1\) and \(\langle Y\rangle = 0\), and the average is \(\cos\omega t\). If it starts along \(y\), it is \(-\sin\omega t\). In the other picture each start would need its own calculation.

## A worked example: a free particle

With no force, \(p\) is constant and

\[
x(t) = x + \frac{p\,t}{m} .
\]

This looks classical, but \(x\) and \(p\) do not commute. The position now and the position later do not commute either:

\[
[x(t), x] = -\frac{i\hbar t}{m} .
\]

By the [[uncertainty-relations|uncertainty relation]] they cannot both be sharp. A particle known to within \(\Delta x\) now will later be spread by at least \(\hbar t/(2m\Delta x)\).

- An electron known to 1 nm spreads at 58 km/s. After a nanosecond the spread is 58 µm.
- A grain of dust of \(10^{-12}\) kg, known equally well, spreads at \(5 \times 10^{-14}\) m/s. After a year it has reached less than 2 µm.

## In a quantum computer

A gate \(U\) turns an observable \(A\) into \(U^\dagger A\,U\). One can start with what is measured at the end of a circuit and carry it backwards to the beginning, gate by gate. For [[clifford-group|Clifford gates]] a product of Pauli matrices always becomes one other such product, so the bookkeeping stays short even for thousands of qubits. This is the idea behind the [[gottesman-knill-theorem|Gottesman–Knill theorem]].

It also shows how influence spreads. The [[controlled-not-gate|controlled-NOT gate]] turns an \(X\) on the control into \(X\) on both qubits. In a large system an observable that begins on one site grows over more and more of its neighbours. It grows at a limited speed, which the [[lieb-robinson-bounds|Lieb–Robinson bounds]] put into numbers. When it covers the whole system, the information that was in one place is [[scrambling|scrambled]].

## When to use which

The Schrödinger picture is better when the state is simple and one wants to know everything about it at one time. The Heisenberg picture is better for a few quantities in many states, for comparing measurements at different times, and for fields. In relativity, position and time should be treated alike. An operator \(\phi(x, t)\) does this, while a state that changes everywhere at once does not. This is why [[quantum-fields|quantum field theory]] is mostly written in the Heisenberg picture.

## Where it leads

If the Hamiltonian has a simple and a complicated part, the time dependence can be divided between the two pictures. That is the [[interaction-picture|interaction picture]]. How the equations of Newton emerge for averages is part of the [[classical-limit|classical limit]].

The chapter [Symmetry and Dynamics](/education/foundations/09-symmetry-and-dynamics.html) of Quantum Foundations connects conserved quantities with symmetries.
