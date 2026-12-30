## When does the order matter?

Put on a sock and then a shoe, or a shoe and then a sock: the order matters. Put on a hat and a glove, and it does not. Numbers behave like the hat and the glove, since \(3 \cdot 5 = 5 \cdot 3\). [[linear-operators|Operators]] in general do not, and in quantum mechanics much depends on which pairs do. The commutator is the tool that measures the difference.

## The definition and its rules

The commutator of two operators is

\[
[A, B] = AB - BA .
\]

It is zero exactly when the order makes no difference, and then \(A\) and \(B\) are said to commute. Three rules follow directly from the definition:

- **Swapping changes the sign:** \([B, A] = -[A, B]\), so everything commutes with itself.
- **It is linear in each place:** \([A, B + C] = [A, B] + [A, C]\).
- **Products split:** \([A, BC] = [A, B]\,C + B\,[A, C]\).

The last rule has the form of the product rule for derivatives. With it, most commutators can be found without writing out a single matrix.

## What commuting buys

Suppose \([A, B] = 0\) and \(\ket a\) is an eigenvector of \(A\), with \(A\ket a = a\ket a\). Then

\[
A\,(B\ket a) = B A \ket a = a\,(B\ket a),
\]

so \(B\ket a\) belongs to the same eigenvalue. If that eigenvalue has only one direction, \(B\ket a\) must be a multiple of \(\ket a\), and \(\ket a\) is an eigenvector of \(B\) as well. If it has several, \(B\) can be diagonalised inside that subspace. For Hermitian operators in finite dimension the conclusion is always the same: two of them commute exactly when there is an orthonormal basis of eigenvectors for both.

In physical terms, two observables commute when one measurement can give the values of both. They are then [[compatible-observables|compatible]].

## Position and momentum

Momentum acts on a wavefunction as \(p = -i\hbar\,d/dx\), and position as multiplication by \(x\). Apply both orders to a function \(f\):

\[
xp f - px f = -i\hbar\, x f' + i\hbar\,(xf)' = i\hbar f .
\]

This holds for every \(f\), so

\[
[x, p] = i\hbar\, I .
\]

This is the canonical commutation relation, from which much of quantum mechanics can be derived. By the product rule, \([x, p^2] = 2i\hbar\,p\), and in general \([x, p^n] = i\hbar\,n\,p^{n-1}\): taking the commutator with \(x\) differentiates with respect to \(p\).

No matrices of finite size satisfy the relation. The trace of \(XP\) equals the trace of \(PX\), so the trace of any commutator is 0, but the trace of \(i\hbar I\) in dimension \(d\) is \(i\hbar d\). Position and momentum need a space of infinite dimension.

## Two things a commutator controls

**How sharp two observables can be.** If \(\Delta A\) is the spread of the results of \(A\) in the state \(\ket\psi\), then

\[
\Delta A\,\Delta B \ge \tfrac12\,\big|\bra\psi [A, B] \ket\psi\big| .
\]

For position and momentum the right side is \(\hbar/2\) in every state. This is one of the [[uncertainty-relations|uncertainty relations]].

**How an observable changes in time.** With a [[hamiltonian|Hamiltonian]] \(H\), the average \(\langle A \rangle\) of an observable that does not itself depend on time obeys

\[
\frac{d}{dt}\langle A \rangle = \frac{i}{\hbar}\,\big\langle [H, A] \big\rangle .
\]

An observable that commutes with \(H\) keeps its average, and in fact the probability of each of its values. It is conserved.

## A worked example

Take a qubit and the three matrices

\[
\begin{gathered}
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad
Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \\
Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} .
\end{gathered}
\]

Multiplying out gives \(XY = iZ\) and \(YX = -iZ\), so \([X, Y] = 2iZ\). In the same way \([Y, Z] = 2iX\) and \([Z, X] = 2iY\). No two of them commute, and no two share an eigenvector.

First, the uncertainty. In the state \(\ket0\) the results of \(X\) and of \(Y\) are both fair coins with values \(\pm1\), so \(\Delta X = \Delta Y = 1\). The bound is \(\tfrac12|\bra0 2iZ \ket0| = 1\). The product of the spreads is as small as the bound allows.

Second, the motion. Let \(H = \tfrac12\hbar\omega Z\), a spin in a magnetic field along \(z\). Then

\[
\frac{d}{dt}\langle X \rangle = \frac i\hbar \cdot \frac{\hbar\omega}2 \cdot \langle 2iY \rangle = -\omega\langle Y \rangle,
\]

\[
\frac{d}{dt}\langle Y \rangle = \omega\langle X \rangle, \qquad
\frac{d}{dt}\langle Z \rangle = 0 .
\]

These are the equations of a point moving in a circle. Starting from \(\langle X \rangle = 1\) and \(\langle Y \rangle = 0\), the solution is \(\langle X \rangle = \cos\omega t\), \(\langle Y \rangle = \sin\omega t\). The spin turns around the field at the rate \(\omega\), and its component along the field is conserved. Three commutators gave the whole motion, without solving for the state.

## Where it leads

Moving the time dependence from the states to the operators gives the [[heisenberg-picture|Heisenberg picture]], where the commutator with \(H\) is the equation of motion. The relations between \(X\), \(Y\) and \(Z\) are, up to a factor, those of [[angular-momentum|angular momentum]], and its allowed values follow from them alone. The [[quantum-harmonic-oscillator|harmonic oscillator]] can be solved in the same way.

When \(A\) and \(B\) do not commute, \(e^{A+B}\) is not \(e^A e^B\). The [[baker-campbell-hausdorff-formula|Baker–Campbell–Hausdorff formula]] writes the correction in terms of commutators, and [[product-formulas|product formulas]] use this to simulate a Hamiltonian piece by piece. In error correction, a set of commuting operators can be checked together, which is the basis of [[stabilizer-codes|stabilizer codes]].

The chapter [Observables and Uncertainty](/education/foundations/10-observables.html) of Quantum Foundations treats commuting observables in detail.
