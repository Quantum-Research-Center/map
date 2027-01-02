## How do you check a state without looking at it?

To protect a classical bit, store it three times and take a vote. For a [[qubits|qubit]] both halves of this plan fail. The [[no-cloning-theorem|no-cloning theorem]] forbids the copies, and reading them for the vote would destroy the superposition. A quantum code needs questions that reveal what went wrong and say nothing about what is stored. Stabilizer codes are built entirely out of such questions.

## Describing a state by what leaves it alone

A state can be given by its amplitudes. It can also be given by operators that do not change it. For one qubit, \(\ket0\) is the only state, up to a phase, with \(Z\ket\psi = \ket\psi\), and \(\ket+ = (\ket0 + \ket1)/\sqrt2\) the only one with \(X\ket\psi = \ket\psi\). For two qubits the [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\) is the only state left alone by both \(X \otimes X\) and \(Z \otimes Z\).

An operator that leaves a state alone is said to stabilize it. The operators used here are products of [[pauli-gates|Pauli gates]], one of \(I, X, Y, Z\) for each qubit, with a sign. Two facts about them carry the whole theory.

- Each has square \(I\), and apart from \(\pm I\) its eigenvalues are \(+1\) and \(-1\), each on half of the space.
- Any two of them either commute or anticommute, \(AB = \pm BA\). They anticommute exactly when they differ, with neither being \(I\), on an odd number of qubits.

## The code

Choose \(m\) of these operators, \(S_1, \dots, S_m\), that commute with each other, none of them a product of the others, and such that no product of them equals \(-I\). The code is the set of states that all of them leave alone:

\[
S_1\ket\psi = \ket\psi, \quad \dots, \quad S_m\ket\psi = \ket\psi .
\]

Each condition keeps half of the space. For \(n\) qubits the code therefore has dimension \(2^n/2^m = 2^{n-m}\), room for \(k = n - m\) logical qubits. Commuting is essential: if \(S_1S_2 = -S_2S_1\), a state left alone by both would satisfy \(\ket\psi = -\ket\psi\), and there is none.

The list of \(m\) operators is short, although the states of the code may have \(2^n\) amplitudes.

## Finding an error

Let an error \(E\), itself a product of Pauli gates, strike a state of the code. Then for each \(i\)

\[
S_i\,E\ket\psi = \pm E\,S_i\ket\psi = \pm E\ket\psi ,
\]

with the plus sign if \(S_i\) commutes with \(E\) and the minus sign if not. The damaged state is an eigenstate of every \(S_i\). Measuring them changes nothing further, and gives a list of signs called the syndrome. The signs depend on \(E\) and not on \(\ket\psi\), so the measurement says what happened and is silent about what is stored.

An error is one of three kinds.

- **It anticommutes with some check.** Then it is detected.
- **It is itself a product of the checks,** up to a sign. Then it leaves the code states alone, and does no harm.
- **It commutes with all checks without being a product of them.** Then it changes one code state into another and nobody notices. These are the logical operations.

The smallest number of qubits on which an operator of the third kind acts is the distance \(d\) of the code. Any errors on up to \((d-1)/2\) qubits can be corrected.

It is enough to deal with Pauli errors. An arbitrary error on one qubit is a combination of \(I, X, Y\) and \(Z\), and measuring the syndrome leaves one of the four.

## A worked example

Take three qubits and the checks \(Z_1Z_2\) and \(Z_2Z_3\), where \(Z_1\) means \(Z\) on the first qubit. They ask whether neighbouring bits are equal. The code has dimension \(2^{3-2} = 2\) and contains the states

\[
\alpha\ket{000} + \beta\ket{111} .
\]

These are not three copies of a qubit. Flipping one qubit gives:

- no error: signs \(+\,+\)
- \(X_1\): signs \(-\,+\)
- \(X_2\): signs \(-\,-\)
- \(X_3\): signs \(+\,-\)

The four cases have four different syndromes, so the flipped qubit is known and can be flipped back. After \(X_2\), for example, the state is \(\alpha\ket{010} + \beta\ket{101}\). The answers "1 and 2 differ, 2 and 3 differ" are the same for both parts, whatever \(\alpha\) and \(\beta\) are.

The code has a weakness. \(Z_1\) commutes with both checks and is not a product of them, and it turns \(\beta\) into \(-\beta\). A single phase error passes unseen, so the distance is 1.

To catch both kinds, more checks are needed. The smallest code that corrects any error on one qubit uses five qubits and the four checks

\[
\begin{aligned}
&XZZXI, \quad IXZZX, \\
&XIXZZ, \quad ZXIXZ .
\end{aligned}
\]

One qubit can suffer \(X\), \(Y\) or \(Z\) in five places, 15 errors, and with "no error" that makes 16 cases. Four checks have \(2^4 = 16\) syndromes. Each case gets one of its own, with none left over.

## Why they are everywhere

Because the description is short, circuits made of [[clifford-group|Clifford gates]] can be followed on an ordinary computer by updating the list of checks, which is the [[gottesman-knill-theorem|Gottesman–Knill theorem]]. This makes codes easy to design and to test. It also means that such circuits alone give no quantum advantage, and that something further has to be added for a full quantum computer.

## Where it leads

[[css-codes|CSS codes]] keep the checks made of \(X\) apart from those made of \(Z\), and so reduce the design to classical codes. The [[surface-code|surface code]] has checks on at most four neighbouring qubits and is the best known of the codes being built. How the checks are measured with faulty gates is the subject of [[syndrome-measurement|syndrome measurement]], and [[quantum-ldpc-codes|quantum LDPC codes]] look for more logical qubits with checks that stay small.

The chapter [Stabilizer Codes](/education/error-correction/03-stabilizer-codes.html) of Quantum Error Correction develops the method with more examples.
