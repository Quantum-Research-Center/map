## What does "if" mean for a quantum computer?

Every program contains instructions of the form "if this bit is 1, do that". In a quantum program the bit may be in a superposition of 0 and 1. The instruction must then be carried out and not carried out at once, and the two branches must stay able to interfere. The gate that does this is a controlled unitary.

## The gate

Let \(U\) be any [[unitary-operators|unitary]] on a target of one or more qubits. The controlled version adds a control qubit:

\[
C_U = \ketbra00 \otimes I + \ketbra11 \otimes U .
\]

If the control is \(\ket0\), nothing happens. If it is \(\ket1\), \(U\) acts. For a superposition both terms contribute:

\[
\big(\alpha\ket0 + \beta\ket1\big)\ket\psi \mapsto \alpha\ket0\ket\psi + \beta\ket1\,U\ket\psi .
\]

The [[controlled-not-gate|controlled-NOT]] is the case \(U = X\). No measurement takes place. Reading the control first and then deciding would give the same statistics for the bits, but it would destroy the superposition.

## The phase goes to the control

Suppose that the target is in an eigenstate of \(U\), so that \(U\ket u = e^{i\phi}\ket u\). Then

\[
\big(\alpha\ket0 + \beta\ket1\big)\ket u \mapsto \big(\alpha\ket0 + e^{i\phi}\beta\ket1\big)\ket u .
\]

The target is unchanged and the control has picked up the phase. This is [[phase-kickback|phase kickback]]. It turns something that cannot be observed into something that can. Applied to \(\ket u\) alone, \(U\) only changes the overall phase, which no measurement detects. With a control, the phase stands between two branches.

To read it, start the control in \((\ket0 + \ket1)/\sqrt2\), apply \(C_U\), then a [[hadamard-gate|Hadamard gate]], and measure. The probability of 0 is

\[
\tfrac14\,\big|1 + e^{i\phi}\big|^2 = \cos^2\frac\phi2 .
\]

The circuit is an interferometer with \(U\) in one arm. If the target is not in an eigenstate, the average outcome of the control gives the real part of \(\bra\psi U\ket\psi\). This is the [[hadamard-test|Hadamard test]].

## The overall phase matters

The gates \(U\) and \(e^{i\alpha}U\) are the same operation when used alone. Their controlled versions are different, since

\[
\ketbra00 \otimes I + \ketbra11 \otimes e^{i\alpha}U
\]

contains an extra [[phase-gate|phase gate]] on the control. This has a curious consequence. Given a sealed box that performs an unknown \(U\), one cannot build the controlled version from it by using it once inside a circuit, because the box does not fix which of the phases is meant. [[no-control-unknown-unitary|The theorem]] concerns the box, not the gate: whoever knows how \(U\) is built can control it, for example by controlling each gate in its circuit.

## A worked example

How is such a gate made from standard parts? Take the phase gate \(P(\phi)\), which multiplies \(\ket1\) by \(e^{i\phi}\). Its controlled version multiplies \(\ket{11}\) by \(e^{i\phi}\) and leaves the other three states alone. On a basis state \(\ket{a, b}\) the phase is \(\phi\,ab\).

For bits there is an identity between the product and addition without carrying:

\[
ab = \tfrac12\big(a + b - (a \oplus b)\big) .
\]

Check \(a = b = 1\): \(\tfrac12(1 + 1 - 0) = 1\). Each term on the right depends on a single bit, and a controlled-NOT can produce \(a \oplus b\). This gives the circuit:

- \(P(\phi/2)\) on the first qubit and \(P(\phi/2)\) on the second,
- a controlled-NOT, after which the second qubit holds \(a \oplus b\),
- \(P(-\phi/2)\) on the second qubit,
- the controlled-NOT again, to restore \(b\).

Two controlled-NOTs and three one-qubit gates are enough. For \(\phi = \pi\) the result is the [[controlled-z-gate|controlled-Z gate]], and for \(\phi = \pi/2^k\) these are the gates of the [[quantum-fourier-transform|quantum Fourier transform]].

The formula also shows that control and target play the same part here, because \(ab = ba\). A controlled phase has no direction.

The same number suffices in general. Barenco and co-workers showed in 1995 that every controlled one-qubit gate can be made with two controlled-NOTs. The idea is to find gates with \(ABC = I\) and \(AXBXC = U\) up to a phase. If the control is 0, the three gates cancel. If it is 1, the two flips turn them into \(U\).

## Powers

Algorithms often need the controlled version of \(U\) applied many times. If the control is a register holding a number \(x\), the task is

\[
\ket x\ket\psi \mapsto \ket x\,U^x\ket\psi .
\]

It does not take \(x\) separate decisions. Write \(x\) in binary. The bit worth \(2^j\) controls the gate \(U^{2^j}\), so an \(n\)-bit number needs \(n\) controlled gates. Whether this is cheap depends on whether \(U^{2^j}\) has a short circuit of its own. For most \(U\) it has not. For multiplication modulo \(N\) it has, by repeated squaring, and that is why factoring is fast.

## Where it leads

With the phases of several controls combined, one obtains [[phase-estimation|phase estimation]], which reads an eigenvalue digit by digit. Two controls lead to the [[toffoli-gate|Toffoli gate]] and to [[multi-controlled-gates|multi-controlled gates]]. In [[block-encoding|block encoding]], controlled gates combine unitaries into sums that are not unitary.

The chapter [Quantum Queries and Phase Kickback](/education/computing/07-queries-phase-kickback.html) of Quantum Computing puts phase kickback to work.
