## How does one qubit influence another?

Gates on single qubits can never make two of them depend on each other. For a computer that is not enough: even adding two bits needs an operation whose effect on one bit depends on the other. The simplest such operation flips one bit if the other is 1. Its quantum version, the controlled-NOT or CNOT gate, is where entanglement in most circuits comes from.

## The gate

The first qubit is the control, the second the target:

\[
\begin{aligned}
\ket{00} &\mapsto \ket{00}, & \ket{01} &\mapsto \ket{01}, \\
\ket{10} &\mapsto \ket{11}, & \ket{11} &\mapsto \ket{10} .
\end{aligned}
\]

In one formula, \(\ket{a, b} \mapsto \ket{a, a \oplus b}\), where \(\oplus\) is addition without carrying. As an operator,

\[
C = \ketbra00 \otimes I + \ketbra11 \otimes X ,
\]

where \(X\) is the [[pauli-gates|bit flip]]. It only exchanges two basis states, so it is unitary. Applied twice it does nothing, \(C^2 = I\).

On basis states this is a classical gate. What it does to superpositions then follows by linearity:

\[
\big(\alpha\ket0 + \beta\ket1\big)\ket0 \mapsto \alpha\ket{00} + \beta\ket{11} .
\]

If \(\alpha\) and \(\beta\) are both nonzero, a product has become an entangled state. For \(\alpha = \beta\) it is a [[bell-states|Bell state]]. The control has not been copied, which the [[no-cloning-theorem|no-cloning theorem]] would forbid. It has been correlated with the target.

## The influence goes both ways

The names suggest that the control acts and the target is acted on. That is true only in one basis. Take the target in \(\ket- = (\ket0 - \ket1)/\sqrt2\). A flip turns it into \(-\ket-\), so

\[
\ket a\ket- \mapsto (-1)^a\,\ket a\ket- .
\]

The target is unchanged, and the sign can be counted with the control: \(\ket+\ket- \mapsto \ket-\ket-\). It is the control that has changed. In the basis \(\ket\pm\) the two roles are exchanged.

This effect, called [[phase-kickback|phase kickback]], is the working part of many algorithms. A function is computed into a target prepared in \(\ket-\), and its values appear as signs on the input, where interference can reach them.

## How errors travel

Pass a Pauli gate through a CNOT and it comes out as another:

- a bit flip on the control becomes a flip on both qubits,
- a bit flip on the target stays where it is,
- a phase flip on the control stays where it is,
- a phase flip on the target becomes one on both.

For example \(C(X \otimes I) = (X \otimes X)C\). So a CNOT spreads errors: flips go forward, from control to target, and phases go backward. One fault can become two. In error correction, where checks are measured with CNOT gates, circuits are arranged so that this spreading stays harmless, which is the task of [[fault-tolerant-gates|fault-tolerant design]].

## A worked example

Three CNOT gates exchange two qubits. Let the first have control 1 and target 2, the second control 2 and target 1, the third again control 1 and target 2. Follow a basis state:

\[
\ket{a, b} \to \ket{a,\, a \oplus b} \to \ket{b,\, a \oplus b} \to \ket{b, a} .
\]

In the second step \(a \oplus (a \oplus b) = b\), and in the third \(b \oplus (a \oplus b) = a\). By linearity the circuit exchanges every pair of states, entangled ones included. This is the [[swap-gate|SWAP gate]].

It has a price. On a chip where only neighbours can interact, qubits have to be moved next to each other by swaps, at three CNOT gates each. If a CNOT fails with probability 0.003, one swap fails with probability of about 0.009. For two qubits ten places apart, nine swaps are needed before they can interact, which is 27 gates, and with the gate itself 28. The probability that none of them fails is \(0.997^{28} \approx 0.92\). The layout of a chip and the choice of the order of gates are therefore as important as the algorithm.

## Why it is enough

Every unitary on any number of qubits can be built from CNOT gates and gates on single qubits. Almost any other gate that entangles two qubits would do instead. Hardware often offers a different one, and the CNOT is then made from it: the [[controlled-z-gate|controlled-Z gate]], for instance, differs only by a Hadamard gate on the target before and after.

Together with the Hadamard and phase gates alone, the CNOT generates the [[clifford-group|Clifford group]]. Circuits of these gates create as much entanglement as one likes and can still be followed on an ordinary computer. Entanglement is necessary for a quantum advantage in such circuits, but it is not sufficient.

## Where it leads

With two controls the gate becomes the [[toffoli-gate|Toffoli gate]], which contains all of classical logic. Replacing the flip by any other operation gives the [[controlled-unitaries|controlled unitaries]] that drive phase estimation. Measuring a check with CNOT gates and an extra qubit is [[syndrome-measurement|syndrome measurement]].

The chapter [Unitary Operators & Quantum Gates](/education/programming/05-gates.html#section-5-3) of Quantum Programming builds circuits with it.
