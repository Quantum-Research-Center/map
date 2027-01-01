## Which changes can a quantum state undergo?

Leave a quantum system to itself, or act on it with a laser pulse, and its state changes. Whatever the change, two things must survive it. The probabilities of all outcomes must still add to one, so a vector of length one must go to a vector of length one. And superpositions must be respected: the change of a sum is the sum of the changes. A linear operator that keeps every length, and that can be undone, is unitary.

## From lengths to inner products

Keeping lengths sounds weaker than keeping [[inner-product|inner products]], but for a linear operator it is the same. The length of a sum contains the inner product of its parts:

\[
\|\phi + \psi\|^2 = \|\phi\|^2 + \|\psi\|^2 + 2\,\mathrm{Re}\braket{\phi}{\psi} .
\]

If \(U\) keeps all three lengths, it keeps the real part of \(\braket{\phi}{\psi}\). Using \(i\ket\psi\) in place of \(\ket\psi\) shows that it keeps the imaginary part as well. So \(\braket{U\phi}{U\psi} = \braket{\phi}{\psi}\) for every pair of states, and moving one \(U\) across the inner product turns this into a statement about \(U\) alone:

\[
\bra\phi U^\dagger U \ket\psi = \braket{\phi}{\psi} \ \text{ for all } \phi, \psi
\]

holds exactly when

\[
U^\dagger U = I .
\]

In finite dimension \(U^\dagger U = I\) already implies \(UU^\dagger = I\), so the adjoint is the inverse, \(U^{-1} = U^\dagger\). In infinite dimension this has to be asked for separately: the operator that sends \(\ket n\) to \(\ket{n+1}\) for \(n = 0, 1, 2, \dots\) keeps every length, but nothing is sent to \(\ket0\), so it cannot be undone from every state. Such an operator is called an isometry.

## Three ways to recognise one

- **By its columns.** The columns of the matrix of \(U\) are the images of the basis vectors. \(U^\dagger U = I\) says that they have length one and are orthogonal to each other. A unitary turns one orthonormal basis into another, and any two orthonormal bases are related by one.
- **By its eigenvalues.** If \(U\ket v = \lambda\ket v\), keeping lengths forces \(|\lambda| = 1\), so every eigenvalue is a phase \(e^{i\theta}\). In finite dimension a unitary also has an orthonormal basis of eigenvectors, and an operator with both properties is unitary. In infinite dimension there may be no eigenvectors at all: shifting every wavefunction along a line is unitary and leaves no state of the line as it was, up to a phase.
- **By its products.** If \(U\) and \(V\) are unitary, so is \(UV\), since \((UV)^\dagger UV = V^\dagger U^\dagger U V = I\). A long sequence of steps is one unitary, undone by running the inverses in reverse order.

Being reversible is not enough. The operator \(\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}\) has an inverse, but it sends \(\ket1\) to \(\ket0 + \ket1\), of squared length 2, so no physical process carries it out with certainty.

## What a unitary cannot do

Because inner products are kept, the overlap of two states is the same after any unitary as before it. Two states that no measurement can tell apart with certainty stay that way: nothing done to a closed system makes states easier to distinguish.

One consequence takes a line. Suppose a single \(U\) could copy unknown states, sending \(\ket\psi\) with a blank register to \(\ket\psi\) twice over, for \(\ket\psi\) and for \(\ket\phi\). The overlap before is \(\braket{\phi}{\psi}\), and after it is \(\braket{\phi}{\psi}^2\). They are equal only if the overlap is 0 or 1. States that are neither identical nor orthogonal cannot be copied, which is the [[no-cloning-theorem|no-cloning theorem]].

## Small steps come from Hermitian operators

A change that happens gradually passes through unitaries close to the identity, \(U = I - i\varepsilon H\) for small \(\varepsilon\). Then

\[
U^\dagger U = I + i\varepsilon\,(H^\dagger - H) + O(\varepsilon^2),
\]

which is \(I\) to first order exactly when \(H = H^\dagger\). Behind every gradual change stands a [[hermitian-operators|Hermitian operator]], and repeating the small step many times gives \(U = e^{-iHt}\). When the change is the passage of time, \(H\) is the [[hamiltonian|Hamiltonian]] divided by \(\hbar\).

## A worked example

Take

\[
\begin{aligned}
U &= \frac{1}{\sqrt2}\begin{pmatrix} 1 & i \\ i & 1 \end{pmatrix}, \\
U^\dagger &= \frac{1}{\sqrt2}\begin{pmatrix} 1 & -i \\ -i & 1 \end{pmatrix} .
\end{aligned}
\]

Its columns have length one, and their inner product is \(\tfrac12(1\cdot i + (-i)\cdot 1) = 0\), so it is unitary. Apply it to two orthogonal states:

\[
\begin{aligned}
&\tfrac15(3\ket0 + 4\ket1) \\
&\quad \mapsto \tfrac{1}{5\sqrt2}\big((3+4i)\ket0 + (4+3i)\ket1\big),
\end{aligned}
\]

\[
\begin{aligned}
&\tfrac15(4\ket0 - 3\ket1) \\
&\quad \mapsto \tfrac{1}{5\sqrt2}\big((4-3i)\ket0 + (-3+4i)\ket1\big) .
\end{aligned}
\]

The probabilities of the first state were \(9/25\) and \(16/25\); they are now \(1/2\) and \(1/2\), and still add to one. The two images are still orthogonal, since their inner product is

\[
\begin{aligned}
&\tfrac1{50}\big((3-4i)(4-3i) + (4-3i)(-3+4i)\big) \\
&\quad = \tfrac1{50}(-25i + 25i) = 0 .
\end{aligned}
\]

The eigenvectors of \(U\) are \((\ket0 \pm \ket1)/\sqrt2\), with eigenvalues \((1 \pm i)/\sqrt2 = e^{\pm i\pi/4}\), both of modulus one. So \(U = e^{i\pi X/4}\), where \(X\) swaps \(\ket0\) and \(\ket1\): a gradual change stopped halfway. Going on for as long again gives \(U^2 = iX\), the full swap up to a phase.

## Where it leads

Every gate of a [[quantum-circuits|quantum circuit]] is a unitary on a few qubits, and [[time-evolution|time evolution]] of a closed system is one for each moment. An open system does not evolve unitarily, but the [[stinespring-dilation|Stinespring dilation]] shows that it always behaves as part of a larger system that does. Symmetries are unitary too, or antiunitary: Wigner proved in 1931 that no other map of states preserves every transition probability.

The [Symmetry and Dynamics](/education/foundations/09-symmetry-and-dynamics.html) chapter of Quantum Foundations derives unitary evolution from these requirements.
