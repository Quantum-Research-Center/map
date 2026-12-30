## Which quantum circuits are easy?

A quantum computer with 1000 qubits cannot be simulated in general, since its state has \(2^{1000}\) numbers. Yet there are circuits on 1000 qubits, full of superposition and entanglement, that a laptop follows without effort.

They are the circuits made of three gates only: the [[hadamard-gate|Hadamard gate]] \(H\), the [[phase-gate|phase gate]] \(S\) and the [[controlled-not-gate|controlled-NOT gate]]. All the operations they can produce form the Clifford group. It marks a border. On this side lie most of error correction and most tests of hardware. A quantum advantage has to come from beyond it.

## Paulis go to Paulis

The [[pauli-gates|Pauli matrices]] \(X, Y, Z\) and their products on several qubits play the part of a system of axes. A Clifford operation is one that turns each axis into another axis, or into its opposite. In formulas, for every product of Paulis \(P\),

\[
C\,P\,C^\dagger = \pm P' ,
\]

with \(P'\) again such a product. For one qubit these are the rotations that turn a cube into itself, 24 in all. The three gates act like this:

\[
\begin{aligned}
H:&\quad X \to Z, \quad Z \to X \\
S:&\quad X \to Y, \quad Z \to Z \\
\text{CNOT}:&\quad XI \to XX, \quad IX \to IX \\
&\quad ZI \to ZI, \quad IZ \to ZZ
\end{aligned}
\]

The table for CNOT shows how errors travel. A bit flip on the control spreads to the target, and a phase flip on the target spreads back to the control.

## A worked example

Two qubits start in \(\ket{00}\). Instead of writing the four amplitudes, name the two Pauli products that leave this state unchanged: \(ZI\) and \(IZ\). Now apply \(H\) to the first qubit and then CNOT, and follow the two products with the table:

\[
\begin{aligned}
ZI &\;\to\; XI \;\to\; XX \\
IZ &\;\to\; IZ \;\to\; ZZ
\end{aligned}
\]

The final state is the one that both \(XX\) and \(ZZ\) leave unchanged. There is exactly one, the [[bell-states|Bell state]]

\[
\frac{\ket{00} + \ket{11}}{\sqrt2} .
\]

No amplitude was calculated. For \(n\) qubits there are \(n\) products to follow, each described by \(2n + 1\) bits. For 1000 qubits that makes 2 million bits, or 250 kilobytes. Every gate changes only a few of them, and measurements can be treated as well. This is the [[gottesman-knill-theorem|Gottesman–Knill theorem]], and it has an uncomfortable message: entanglement alone does not make a computer powerful.

## How large is the group?

There are finitely many Clifford operations, since there are finitely many ways to send axes to axes. Leaving aside the overall phase, the count is

- one qubit: 24,
- two qubits: 11 520,
- three qubits: 92 897 280.

The numbers grow quickly, but they remain finite, while the possible operations on even one qubit form a continuum. So most rotations are missing. A turn by \(90^\circ\) about an axis is in the group, a turn by \(45^\circ\) is not. This missing one is the [[t-gate|T gate]], and it breaks the rule for Paulis:

\[
T\,X\,T^\dagger = \frac{X + Y}{\sqrt2} .
\]

One product has become a sum of two. After \(t\) such gates there may be \(2^t\) terms, and the easy bookkeeping is lost. The best methods known for simulating such circuits still take a time that grows exponentially with the number of T gates, though more slowly than \(2^t\).

## Why error correction likes them

The checks of a [[stabilizer-codes|stabilizer code]] are products of Paulis. Clifford gates turn checks into checks and Pauli errors into Pauli errors. An error found at one time can be carried forward on paper through all later Clifford gates and corrected in the final result, without touching the qubits. This record is called the [[pauli-frame|Pauli frame]].

In many codes some Clifford gates can also be carried out by acting on each physical qubit separately, so that a single fault cannot spread. In the [[surface-code|surface code]] they are done by joining and moving patches. The T gate has no such simple way there. It uses specially prepared [[magic-states|magic states]], and these were long expected to take most of the qubits of a large machine.

## Testing hardware

A random Clifford operation scrambles errors so thoroughly that only their average strength remains. [[randomized-benchmarking|Randomized benchmarking]] uses this. One runs a random sequence of Clifford gates and ends with the one that undoes them all. Finding that last gate is easy, because the sequence can be simulated. Without errors the qubits return to the start. How quickly the success falls with the length of the sequence gives the error per gate. Most gate errors quoted for quantum computers are measured in this or a similar way.

Random Clifford operations are often as good as completely random ones. Up to third-order averages the two cannot be told apart, which makes the group a [[unitary-designs|unitary design]]. The measurement scheme called [[classical-shadows|classical shadows]] is built on it.

## Where it leads

Adding any single gate from outside gives the ability to approximate everything. That is the subject of [[universal-gate-sets|universal gate sets]]. The Clifford group itself is one level of the [[clifford-hierarchy|Clifford hierarchy]], with the Paulis below and the T gate above.

The chapter [Stabilizer Codes](/education/error-correction/03-stabilizer-codes.html) of Quantum Error Correction works with the same bookkeeping.
