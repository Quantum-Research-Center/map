## How do you describe a particle that is not anywhere in particular?

A classical particle has a position, one number for each direction of space. An electron fired at a screen with two slits lands at one spot, but no single path through the slits explains where many of them land. Before it lands, the electron has to be described by something spread over space that can interfere with itself. That something is the wavefunction.

## Amplitudes for every place

A [[state-vectors|state vector]] can be written in any orthonormal basis. For a particle on a line, use the states \(\ket x\) of definite position. There is one for every real \(x\), so the list of components is a function:

\[
\psi(x) = \braket{x}{\psi}, \qquad \ket\psi = \int \psi(x)\ket x\,dx .
\]

The wavefunction is this list. It is not a second object beside the state. It is the state, seen in one basis.

By the [[born-rule|Born rule]], the probability of finding the particle between \(a\) and \(b\) is

\[
\int_a^b |\psi(x)|^2\,dx ,
\]

and over the whole line this must be 1. So \(|\psi(x)|^2\) is a probability per unit length and not a probability. It may be larger than 1 in places, and the probability of one exact point is zero.

The states \(\ket x\) are a convenience. A particle at exactly one point would need a function that is zero everywhere else and still has total probability 1, and there is none. Real states are functions with a finite integral of \(|\psi|^2\).

## The phase carries the motion

Two wavefunctions with the same \(|\psi|^2\) can describe very different states. A wave \(e^{ikx}\) has the same modulus everywhere, and its phase turns steadily from place to place. It belongs to momentum \(p = \hbar k\). The faster the phase turns, the larger the momentum.

In general the momentum operator is \(-i\hbar\,d/dx\), and the same state has a wavefunction for momentum, found by a Fourier transform:

\[
\tilde\psi(p) = \frac1{\sqrt{2\pi\hbar}}\int e^{-ipx/\hbar}\,\psi(x)\,dx .
\]

\(|\tilde\psi(p)|^2\) gives the probabilities of momenta. A function and its Fourier transform cannot both be narrow, which is the [[uncertainty-relations|uncertainty relation]] \(\Delta x\,\Delta p \ge \hbar/2\).

A real wavefunction, such as a standing wave in a box, contains \(p\) and \(-p\) equally, so its average momentum is zero.

## A worked example

Take a particle with the wavefunction

\[
\psi(x) = N e^{-x^2/4s^2} .
\]

Its square is a bell curve of standard deviation \(s\), so \(\Delta x = s\), and the total probability is 1 for \(N = (2\pi s^2)^{-1/4}\).

For the momentum, the average is zero, because \(\psi\) is real. The average of \(p^2\) is

\[
\begin{aligned}
\langle p^2 \rangle &= \hbar^2\int |\psi'(x)|^2\,dx \\
&= \hbar^2\int \frac{x^2}{4s^4}\,|\psi(x)|^2\,dx = \frac{\hbar^2}{4s^2},
\end{aligned}
\]

so \(\Delta p = \hbar/2s\) and

\[
\Delta x\,\Delta p = \frac\hbar2 .
\]

This is the smallest value allowed. Squeezing the particle into a smaller region makes its momentum more uncertain in the same proportion.

Put in numbers. For an electron held within \(s = 0.1\) nm, about the size of an atom, \(\Delta p/m \approx 5.8 \times 10^5\) m/s, and the energy \(\langle p^2\rangle/2m\) is about 0.95 eV. Confinement alone costs energies of the size found in atoms. For a grain of sand of one milligram held within a micrometre, the uncertainty of velocity is \(5 \times 10^{-23}\) m/s, and nobody will ever notice.

Now multiply the same function by \(e^{ikx}\). The probabilities of positions do not change at all, but the average momentum becomes \(\hbar k\). A picture of \(|\psi|^2\) alone would show no difference between a particle at rest and one that is moving.

## Several particles

Two particles do not have two waves in space. They have one wavefunction \(\psi(x_1, x_2)\) of both positions, and for \(n\) particles in three dimensions it is a function of \(3n\) variables. Only if it is a product \(\psi_1(x_1)\,\psi_2(x_2)\) does each particle have a wavefunction of its own. Otherwise they are entangled.

This is why the wave should not be pictured as a substance in ordinary space, and also why molecules are hard to compute. On a grid of 100 points for each variable, ten particles in three dimensions need \(100^{30}\) numbers.

For identical particles the function has to be symmetric or antisymmetric when two of them are exchanged, which separates bosons from fermions.

## Where it leads

The [[schrodinger-equation|Schrödinger equation]] tells how \(\psi\) changes in time, and the [[particle-in-a-box|particle in a box]] and the [[hydrogen-atom|hydrogen atom]] are its first solutions. A localised packet of waves, and how it spreads, is the subject of [[wave-packets|wave packets]]. The [[wigner-function|Wigner function]] shows position and momentum in a single picture.

What the wavefunction is, a thing in the world or a summary of what can be expected, is an old question that the formula does not decide. The [[pbr-theorem|Pusey–Barrett–Rudolph theorem]] narrows the possible answers.

The chapter [Infinite Dimensions](/education/foundations/16-infinite-dimensions.html) of Quantum Foundations gives the mathematics behind \(\ket x\).
