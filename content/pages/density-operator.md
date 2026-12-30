## What is the state when you do not know the state?

A machine prepares \(\ket0\) or \(\ket+\), tossing a fair coin to decide, and does not tell you which. What state should you assign to the particle that comes out? Neither vector is right, and their superposition is a third state that the machine never makes. A harder case is one half of an entangled pair: there the question has no vector as an answer, even for someone who knows everything about the pair. Both cases need a description of a state that is not a vector.

## From probabilities to an operator

Suppose the state is \(\ket{\psi_i}\) with probability \(p_i\), and ask a yes–no question given by a [[projectors|projector]] \(P\). For each \(i\) the [[born-rule|Born rule]] gives \(\bra{\psi_i}P\ket{\psi_i}\), and ordinary probability averages these numbers. Each can be written as a trace, \(\bra{\psi_i}P\ket{\psi_i} = \operatorname{tr}(\ketbra{\psi_i}{\psi_i}P)\), and the trace is linear, so

\[
p(\text{yes}) = \sum_i p_i \bra{\psi_i}P\ket{\psi_i} = \operatorname{tr}(\rho P),
\]

\[
\rho = \sum_i p_i \ketbra{\psi_i}{\psi_i} .
\]

The list of states and probabilities has disappeared into one operator, the density operator \(\rho\). Every prediction depends on \(\rho\) alone.

## What makes an operator a state

- **Trace one:** \(\operatorname{tr}\rho = \sum_i p_i = 1\), because the probabilities add up.
- **Positive:** \(\bra\phi\rho\ket\phi = \sum_i p_i |\braket{\phi}{\psi_i}|^2 \ge 0\) for every \(\ket\phi\), because no probability is negative.

Conversely, every operator with these two properties is the density operator of some preparation. Being positive, it is Hermitian and has an orthonormal basis of eigenvectors with eigenvalues \(\lambda_k \ge 0\) that add to 1. Preparing the \(k\)-th eigenvector with probability \(\lambda_k\) does it.

A known vector \(\ket\psi\) is the special case \(\rho = \ketbra\psi\psi\), called a [[pure-states|pure state]]. Overall phases drop out by themselves: \(e^{i\alpha}\ket\psi\) gives the same \(\rho\). All other states are [[mixed-states|mixed]]. The number \(\operatorname{tr}\rho^2\) tells them apart, being 1 for pure states and less than 1 for mixed ones.

## Reading the matrix

In a chosen basis the diagonal entries of \(\rho\) are the probabilities of the outcomes in that basis. The other entries, called coherences, record the relative phases. The equal superposition \(\ket+\) and a fair coin between \(\ket0\) and \(\ket1\) have the same diagonal and differ in the rest:

\[
\ketbra{+}{+} = \begin{pmatrix} \tfrac12 & \tfrac12 \\ \tfrac12 & \tfrac12 \end{pmatrix}, \qquad
\tfrac12 I = \begin{pmatrix} \tfrac12 & 0 \\ 0 & \tfrac12 \end{pmatrix} .
\]

Measured in the basis \(\ket\pm\), the first always gives \(+\), the second only half the time.

## Different recipes, one state

A fair coin between \(\ket+\) and \(\ket-\) also gives \(\tfrac12 I\). The two machines work differently, yet no measurement on the particles they send out can tell which machine is running, because every probability is \(\operatorname{tr}(\rho P)\) with the same \(\rho\). So a density operator should not be read as "the particle really is in one of these states and we do not know which". There is no single list of states behind it.

## Part of a larger system

Let two systems \(A\) and \(B\) share a pure state, and look at \(A\) alone. A question about \(A\) is the operator \(P \otimes I\), and there is exactly one operator \(\rho_A\) on \(A\) that gives all the probabilities:

\[
\operatorname{tr}(\rho_A P) = \bra\Psi (P \otimes I) \ket\Psi .
\]

It is the [[reduced-density-operator|reduced density operator]], obtained from \(\ketbra\Psi\Psi\) by the partial trace over \(B\). For the [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\) it is \(\tfrac12 I\). Nobody tossed a coin here, and nothing about the pair is unknown. The part is mixed because the pair is entangled.

## A worked example

Return to the machine that makes \(\ket0\) or \(\ket+\) with probability \(\tfrac12\) each:

\[
\begin{aligned}
\rho &= \tfrac12\begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} + \tfrac12\begin{pmatrix} \tfrac12 & \tfrac12 \\ \tfrac12 & \tfrac12 \end{pmatrix} \\
&= \begin{pmatrix} \tfrac34 & \tfrac14 \\ \tfrac14 & \tfrac14 \end{pmatrix} .
\end{aligned}
\]

The trace is 1. Outcome 0 has probability \(\tfrac34\), which is right: half the time it is certain, and half the time it is a fair coin. Also \(\operatorname{tr}\rho^2 = \tfrac9{16} + \tfrac1{16} + \tfrac1{16} + \tfrac1{16} = \tfrac34\), so the state is mixed.

The determinant is \(\tfrac3{16} - \tfrac1{16} = \tfrac18\), so the eigenvalues solve \(\lambda^2 - \lambda + \tfrac18 = 0\):

\[
\lambda_\pm = \frac{2 \pm \sqrt2}{4} \approx 0.854,\ 0.146 .
\]

The eigenvector for the larger one is \(\cos 22.5°\,\ket0 + \sin 22.5°\,\ket1\), halfway between \(\ket0\) and \(\ket+\). A second machine that sends this vector 85.4 % of the time, and the vector orthogonal to it otherwise, cannot be told from the first. Its two states are orthogonal, while those of the first are not.

The larger eigenvalue also answers a practical question. If you must guess one pure state and are then tested against what the machine sent, 0.854 is the best possible probability of passing.

## Where it leads

The density operator is the object on which the rest of quantum information acts. Its [[von-neumann-entropy|von Neumann entropy]] measures how mixed it is, [[trace-distance|trace distance]] and [[fidelity|fidelity]] compare two of them, and [[completely-positive-maps|completely positive maps]] describe how noise changes one. [[thermal-states|Thermal states]] are the density operators of systems at a fixed temperature. [[gleasons-theorem|Gleason's theorem]] shows that nothing more general is needed: in dimension three or more, every consistent way to give probabilities to projectors comes from a density operator.

The [Density Operators](/education/qubit-mechanics/09-density.html) chapter of Qubit Mechanics gives practice with one and two qubits.
