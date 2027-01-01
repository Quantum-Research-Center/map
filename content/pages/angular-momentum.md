## Why does rotation come in steps?

A spinning top can turn at any rate, and its axis can point anywhere. Atoms are more restricted. The size of an electron's angular momentum takes only certain values, and so does its component along any direction one cares to measure. Nobody puts these steps in by hand. They follow from a fact that can be checked with a book on a table: the order of rotations matters.

## Turning a book

Lay a book flat. Turn it by \(90^\circ\) about a vertical axis, then by \(90^\circ\) about an axis running from left to right. Start again and do the same in the other order. The book ends up in two different positions.

In quantum mechanics a quantity is the generator of a motion, as momentum is of shifts. [[observables|Angular momentum]] generates rotations: turning a system by an angle \(\theta\) about the \(z\) axis is the unitary \(e^{-i\theta J_z/\hbar}\). Since rotations about different axes do not commute, neither do their generators. Working out the difference for small angles gives

\[
[J_x, J_y] = i\hbar J_z ,
\]

and the same with \(x, y, z\) moved round in a circle. Two components can therefore not both be sharp, except when the angular momentum is zero. The total \(J^2 = J_x^2 + J_y^2 + J_z^2\) does not change under rotations, and [[commutators|commutes]] with each component. So \(J^2\) and one component, by custom \(J_z\), can be known together.

## The ladder

Everything else follows from the commutators. Define \(J_\pm = J_x \pm iJ_y\). Then

\[
[J_z, J_\pm] = \pm\hbar J_\pm .
\]

If a state has \(J_z = m\hbar\), then \(J_+\) turns it into one with \((m+1)\hbar\), and \(J_-\) into one with \((m-1)\hbar\), without changing \(J^2\). The values of \(J_z\) form a ladder with steps of \(\hbar\).

The ladder must end, because \(J_z^2\) cannot exceed \(J^2\). Let the top be \(m = j\). There \(J_+\) gives zero, and with \(J^2 = J_-J_+ + J_z^2 + \hbar J_z\) one finds

\[
J^2 = \hbar^2\,j(j+1) .
\]

The same argument at the bottom gives \(m = -j\). From \(-j\) to \(j\) one climbs in whole steps, so \(2j\) must be a whole number:

\[
\begin{aligned}
j &= 0,\ \tfrac12,\ 1,\ \tfrac32,\ 2,\ \dots \\
m &= -j,\ -j+1,\ \dots,\ j .
\end{aligned}
\]

There are \(2j + 1\) values of \(m\). No equation of motion was used and no particular system. This holds for atoms, nuclei and molecules alike.

## Whole and half

For a particle moving through space the wavefunction depends on its angle \(\varphi\) as \(e^{im\varphi}\). After a full turn it must return to itself, so \(m\) is whole, and \(j\), then written \(l\), is whole too. These are the [[spherical-harmonics|orbitals]] with \(l = 0, 1, 2, \dots\), called \(s\), \(p\), \(d\).

The half-whole values are allowed by the algebra but cannot come from motion through space. Nature uses them all the same. They belong to [[spin|spin]].

## A worked example

Take \(j = 1\) and a particle with \(m = 1\) along \(z\). What does a measurement along \(x\) give?

The ladder operators have the matrix elements \(J_+\ket m = \hbar\sqrt{j(j+1) - m(m+1)}\,\ket{m+1}\). For \(j = 1\) both roots are \(\sqrt2\), and \(J_x = (J_+ + J_-)/2\) becomes

\[
J_x = \frac{\hbar}{\sqrt2}\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}
\]

in the order \(m = 1, 0, -1\). Its eigenvalues are \(\hbar, 0, -\hbar\), the same as for \(J_z\), as they must be, since no direction is special. The eigenvectors are

\[
\begin{gathered}
\tfrac12(1, \sqrt2, 1), \quad \tfrac{1}{\sqrt2}(1, 0, -1), \\
\tfrac12(1, -\sqrt2, 1) .
\end{gathered}
\]

The state \(m = 1\) is \((1, 0, 0)\). The squares of the first entries give the probabilities \(\tfrac14, \tfrac12, \tfrac14\). The average along \(x\) is zero, as for a top pointing along \(z\). But the single results are not zero, and half of them are as large as they can be.

## Back to the spinning top

In the state with the largest \(m = j\), the size of the angular momentum is \(\hbar\sqrt{j(j+1)}\), slightly more than its component \(\hbar j\). It never points exactly along an axis. The rest is in the other two components, with

\[
\langle J_x^2 + J_y^2\rangle = \hbar^2\big(j(j+1) - j^2\big) = \hbar^2 j .
\]

Compared with the length, this sideways part is about \(1/\sqrt j\). For \(j = \tfrac12\) it is larger than the part along the axis. For a coin of one gram and one centimetre radius, spinning once a second, \(j\) is about \(3 \times 10^{27}\), and the axis is uncertain by about \(2 \times 10^{-14}\) of a radian. The steps of \(\hbar\) are there too, but each is only one part in \(3 \times 10^{27}\) of the whole.

## Where it leads

If a system looks the same from all directions, its [[hamiltonian|Hamiltonian]] commutes with the angular momentum, which is then conserved. This is why the states of the [[hydrogen-atom|hydrogen atom]] are labelled by \(l\) and \(m\). Combining two angular momenta follows its own rules, the [[addition-of-angular-momenta|addition of angular momenta]].

The chapter [Symmetry and Dynamics](/education/foundations/09-symmetry-and-dynamics.html) of Quantum Foundations explains how symmetries give conserved quantities.
