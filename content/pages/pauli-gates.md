## What are the simplest things to do to a qubit?

A classical bit allows one change: flip it. A [[qubits|qubit]] has a second property that can be flipped, the sign between its two parts. Flipping one, flipping the other and flipping both are the three Pauli gates. They are the simplest operations on a qubit, and with doing nothing they are enough to write every other operation on a qubit as a weighted sum.

## The three gates

\[
\begin{gathered}
X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}, \quad
Y = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix}, \\
Z = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} .
\end{gathered}
\]

- **The bit flip** \(X\) exchanges \(\ket0\) and \(\ket1\).
- **The phase flip** \(Z\) leaves \(\ket0\) alone and turns \(\ket1\) into \(-\ket1\). It exchanges \(\ket+\) and \(\ket-\), where \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\).
- **Both together** give \(Y = iXZ\). The factor \(i\) is a phase on the whole state and has no effect by itself.

So \(X\) does in one basis exactly what \(Z\) does in the other. Neither is more basic. The Hadamard gate, which exchanges the two bases, also exchanges the gates: \(HXH = Z\).

On the [[bloch-sphere|Bloch sphere]] each is a half turn about one of the three axes.

## Their algebra

All that is needed about them fits in two lines:

\[
X^2 = Y^2 = Z^2 = I,
\]

\[
XY = iZ, \quad YZ = iX, \quad ZX = iY .
\]

In the opposite order the sign changes, \(YX = -iZ\), so any two different ones anticommute: \(XY = -YX\). Each is unitary and Hermitian at once, which is rare. Being unitary, it is something one can do. Being Hermitian, it is something one can measure, with the results \(+1\) and \(-1\). Measuring \(Z\) is the measurement in the basis \(\ket0, \ket1\).

## Everything else is made of them

The four matrices \(I, X, Y, Z\) form a basis of all \(2 \times 2\) matrices. Three consequences are used every day.

**States.** Every state of a qubit is

\[
\rho = \tfrac12\big(I + xX + yY + zZ\big),
\]

where \(x\), \(y\) and \(z\) are the averages of the three measurements. Three averages determine the state.

**Gates.** Every unitary on one qubit is, up to a phase, a rotation about some axis \((n_x, n_y, n_z)\) of length one:

\[
\begin{aligned}
&e^{-i\theta(n_xX + n_yY + n_zZ)/2} \\
&\ = \cos\tfrac\theta2\,I - i\sin\tfrac\theta2\,(n_xX + n_yY + n_zZ) .
\end{aligned}
\]

**Errors.** Whatever goes wrong with one qubit is a combination of \(I\), \(X\), \(Y\) and \(Z\). A code that can correct the three Pauli errors can therefore correct every error on that qubit. This turns a continuous range of possible faults into a list of three.

For \(n\) qubits the products of these matrices, one for each qubit, are a basis of all operators. There are \(4^n\) of them.

## A worked example

A gate that should do nothing turns the qubit slightly, by an angle \(\theta\) about the \(x\) axis:

\[
E = \cos\tfrac\theta2\,I - i\sin\tfrac\theta2\,X .
\]

Suppose the qubit belongs to a code whose checks can tell "no error" from "\(X\)". Before the checks are measured, the state is a superposition of both cases. The measurement selects one: no error with probability \(\cos^2(\theta/2)\), a complete bit flip with probability \(\sin^2(\theta/2)\). For \(\theta = 0.1\), about six degrees, the second probability is 0.0025. Almost always the check removes the small error entirely. In the rare other case the flip is known and can be undone.

Without checks, small turns add up. After 10 of them in the same direction the angle is 1 and the probability of a flip is \(\sin^2(0.5) \approx 0.23\). If a check follows every step, the probability that any flip has occurred is only about \(10 \times 0.0025 = 0.025\), and each would have been noticed.

## Free of charge

Many machines do not carry out Pauli gates at all. A \(Z\) before a measurement in the basis \(\ket0, \ket1\) changes nothing, and an \(X\) only exchanges the two results, which can be done on paper. In circuits made of [[clifford-group|Clifford gates]] a Pauli gate can always be pushed to the end, where it becomes another Pauli gate. A classical computer keeps the record, called the Pauli frame, and the corrections in [[quantum-teleportation|teleportation]] and in error correction are usually handled in this way.

It also shows what they cannot do. Pauli gates move the states \(\ket0, \ket1, \ket\pm\) only among themselves, and by themselves never make a superposition out of \(\ket0\).

## Where it leads

Products of Pauli gates that commute with each other define the [[stabilizer-codes|stabilizer codes]]. The [[controlled-not-gate|CNOT gate]] is an \(X\) that depends on another qubit, and other [[controlled-unitaries|controlled gates]] follow the same plan. As observables of a spin, the same matrices multiplied by \(\hbar/2\) are the components of its angular momentum, which is where Pauli introduced them in 1927.

The chapter [Unitary Operators & Quantum Gates](/education/programming/05-gates.html) of Quantum Programming runs them in code.
