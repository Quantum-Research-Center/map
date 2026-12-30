## Why write vectors with angle brackets?

A column of numbers describes a state only after a basis has been chosen, and changing the basis changes every number. Yet the state is the same. Dirac looked for a way of writing in which the state itself appears, without a basis, and in which the common calculations almost do themselves. He introduced it in 1939, and nearly all of quantum mechanics is now written in it.

## Kets and bras

A **ket** \(\ket\psi\) is a [[state-vectors|state vector]]. What stands inside is only a label. It may be a letter, a number, an arrow or a word: \(\ket0\), \(\ket\uparrow\), \(\ket{E_3}\). In particular \(\ket0\) is a vector of length one and not the zero vector.

A **bra** \(\bra\phi\) is a machine that takes a vector and returns a number, its [[inner-product|inner product]] with \(\ket\phi\):

\[
\bra\phi : \ket\psi \mapsto \braket\phi\psi .
\]

Together they make a bracket, which is where the names come from. In a basis a ket is a column and the bra with the same label is a row with the complex conjugate entries:

\[
\ket\psi = \begin{pmatrix} a \\ b \end{pmatrix}, \qquad
\bra\psi = \begin{pmatrix} a^* & b^* \end{pmatrix} .
\]

So \(\braket\phi\psi = \braket\psi\phi^*\), and taking the bra of \(\alpha\ket\psi\) gives \(\alpha^*\bra\psi\).

## Order decides the kind

The same two symbols in the two orders mean different things.

- **Bra then ket** is a number: \(\braket\phi\psi\).
- **Ket then bra** is an operator: \(\ketbra\psi\phi\). It turns \(\ket\chi\) into \(\ket\psi\) times the number \(\braket\phi\chi\).

No brackets are needed in \(\ket\psi\braket\phi\chi\), because reading it either way gives the same. This is the reason the notation works so well: products may be regrouped freely, and numbers may be moved to where they are useful.

For a vector of length one, \(\ketbra\psi\psi\) is the [[projectors|projector]] onto it. An operator \(A\) between a bra and a ket, \(\bra\phi A\ket\psi\), is again a number, and \(\bra\psi A\ket\psi\) is the average of an observable. An operator moves from the ket to the bra by its adjoint: \(\bra\phi A\ket\psi\) is the inner product of \(A^\dagger\ket\phi\) with \(\ket\psi\).

Two systems side by side are written \(\ket\psi\ket\phi\) or \(\ket{\psi\phi}\), short for the [[tensor-product|tensor product]] \(\ket\psi \otimes \ket\phi\).

## The useful identity

For every orthonormal basis,

\[
\sum_i \ketbra ii = I .
\]

Each term keeps one component of a vector, and all of them together keep everything. Since \(I\) may be inserted anywhere, this one line replaces a number of rules.

- **Components:** \(\ket\psi = \sum_i \ket i\braket i\psi\).
- **Matrix product:** \(\bra iAB\ket j = \sum_k \bra iA\ket k\bra kB\ket j\).
- **Total probability:** \(\braket\psi\psi = \sum_i |\braket i\psi|^2\).
- **Change of basis:** the components in another basis are \(\braket{e_j}\psi = \sum_i \braket{e_j}i\braket i\psi\).

## A worked example

Let \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\) and \(\ket\psi = \tfrac35\ket0 + \tfrac45\ket1\). To write \(\ket\psi\) in the basis \(\ket\pm\), insert the identity:

\[
\ket\psi = \ket+\braket+\psi + \ket-\braket-\psi .
\]

The numbers are

\[
\begin{aligned}
\braket+\psi &= \tfrac1{\sqrt2}\big(\tfrac35 + \tfrac45\big) = \tfrac7{5\sqrt2}, \\
\braket-\psi &= -\tfrac1{5\sqrt2} ,
\end{aligned}
\]

with squares \(\tfrac{49}{50}\) and \(\tfrac1{50}\), which add to 1.

Next, the operator \(H = \ketbra+0 + \ketbra-1\). It can be read without any matrix: it sends \(\ket0\) to \(\ket+\) and \(\ket1\) to \(\ket-\). It is unitary, because

\[
\begin{aligned}
H^\dagger H &= \big(\ketbra0+ + \ketbra1-\big)\big(\ketbra+0 + \ketbra-1\big) \\
&= \ketbra00 + \ketbra11 = I .
\end{aligned}
\]

Four products appear, and two vanish because \(\braket+- = 0\). Writing out \(\ket\pm\) gives the matrix of the Hadamard gate,

\[
H = \tfrac1{\sqrt2}\big(\ketbra00 + \ketbra01 + \ketbra10 - \ketbra11\big) .
\]

## Where care is needed

- The label is not a value to calculate with. \(\ket1 + \ket2\) is not \(\ket3\).
- Scaling a label and scaling a vector are different: \(\ket{2x}\) is a particle at \(2x\), and \(2\ket x\) is a longer vector.
- For continuous quantities such as position, \(\ket x\) is not a true state, and sums become integrals. The notation carries on as before, but the mathematics under it needs more care.

## Where it leads

The states of one [[qubits|qubit]] and all [[quantum-circuits|quantum circuits]] are written this way. Operators built from kets and bras are treated under [[outer-product|outer product]].

The chapter [Inner Products and Dirac Notation](/education/qubit-mechanics/02-inner-products.html) of Qubit Mechanics gives practice.
