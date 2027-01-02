## How many different gates does a computer need?

A classical computer can be built from one kind of part. The NAND gate gives 0 only if both of its inputs are 1, and every calculation can be composed of NANDs. This is why a chip with billions of transistors can be designed at all.

For quantum computers the question is harder. There is a continuum of operations, even on one qubit: a rotation can have any angle. No finite list can contain them all. The surprising answer is that a handful of gates is enough, if one is content to come as close as desired.

## Exact and approximate

Two statements are meant by universality.

**Exact.** Every operation on \(n\) qubits is a product of [[controlled-not-gate|controlled-NOT gates]] and operations on single qubits. So one kind of two-qubit gate suffices, and nearly [[two-qubit-gates-universal|any other two-qubit gate]] would do as well, as long as it can entangle. This is what hardware offers. The angles of its [[rotation-gates|rotations]] are set by the length or strength of a pulse.

**Approximate.** With a finite set of gates, one can come as close as one likes to every operation. The usual set is

\[
\{\,H,\; S,\; T,\; \text{CNOT}\,\} .
\]

The first two and the last generate the [[clifford-group|Clifford group]], a finite set of operations that a classical computer can follow. The [[t-gate|T gate]], a rotation by \(45^\circ\) about the \(z\) axis, makes the difference. Error-corrected computers work in this way, because a code can apply only finitely many gates directly to its encoded qubits.

## How a finite set fills a continuum

Combine \(T\), a turn by \(45^\circ\) about \(z\), with \(HTH\), a turn by \(45^\circ\) about \(x\). The product of the two is a rotation about some slanted axis by an angle \(\theta\) with

\[
\cos\frac\theta2 = \cos^2\frac\pi8 = 0.8536 ,
\]

which gives \(\theta = 62.80^\circ\). This angle is not a fraction of a full turn. Repeating the rotation never leads back to the start, and its multiples come as close as desired to every angle.

Suppose that a turn by \(45^\circ\) about the slanted axis is wanted:

- After 58 repetitions the angle is \(42.4^\circ\).
- After 316 it is \(44.6^\circ\).
- After 1795 it is \(44.98^\circ\).

A second slanted axis, from the same gates in another order, then gives all rotations. So the set is universal.

## A worked example

This method is far too slow. Ten times the accuracy needs about ten times as many gates. The [[solovay-kitaev-theorem|Solovay–Kitaev theorem]] says that cleverly chosen sequences do much better: the length grows only as a power of the logarithm of the accuracy. For rotations about \(z\), the best known method without extra qubits or measurements typically needs about

\[
3\log_2\frac1\varepsilon
\]

T gates for the accuracy \(\varepsilon\).

- \(\varepsilon = 10^{-8}\): about 80 T gates.
- \(\varepsilon = 10^{-10}\): about 100 T gates.

A hundred times better costs only 20 gates more. Consider a program with a million rotations and a total error of at most 1 %. In the worst case the errors add, so each rotation must be good to \(10^{-8}\). It then takes \(80 \times 10^6\) T gates. The number of T gates is the usual measure for the cost of large quantum programs, and a good deal of research goes into lowering it.

## Universal is not the same as fast

That every operation can be built does not mean that it can be built with few gates. A general operation on \(n\) qubits has about \(4^n\) free angles, and each must be set by some gate. For 20 qubits that is a million million. [[gate-count-lower-bound|Almost all operations]] are out of reach in this sense, for every gate set and for ever. Quantum algorithms are the rare operations that need few gates and are useful nonetheless.

On the other hand, it hardly matters which universal set is chosen. Each can imitate the others with little extra effort. So one may speak of what a quantum computer can do efficiently without saying which gates it has. The class of problems is called [[bqp|BQP]].

## Other complete sets

- The [[toffoli-gate|Toffoli gate]] does all classical reversible computing, given a few extra bits with fixed values. With the Hadamard gate added, it can do all quantum computing, even though neither contains an imaginary number.
- Swapping [[anyons|anyons]] in certain two-dimensional materials would give universal gates by geometry alone, which is the hope of [[topological-quantum-computing|topological quantum computing]]. For the simplest kinds of anyon, including [[majorana-zero-modes|Majorana modes]], the set is not complete.
- [[measurement-based-computation|Measurements on single qubits]] suffice if a large entangled state is ready beforehand.

## Where it leads

No code lets every gate of a universal set act on its qubits one at a time. This is the [[eastin-knill-theorem|Eastin–Knill theorem]]. At least one gate must come by a detour, usually through [[magic-state-distillation|distilled magic states]]. Turning a given operation into gates is the task of [[gate-decomposition|gate decomposition]].

The chapter [Quantum Circuits and Universality](/education/computing/08-circuits-universality.html) of Quantum Computing proves the main statements.
