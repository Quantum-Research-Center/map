## Can classical codes protect a quantum state?

Error correction is much older than quantum computing. Codes for telephone lines, discs and space probes have been studied since the 1940s, and there is a large supply of good ones. A qubit can suffer two kinds of errors, flips of the bit and flips of the phase. In 1996 Calderbank and Shor, and independently Steane, found a way to use one classical code against each. The result is named CSS after them.

## Classical codes in one minute

A linear code is given by a list of parity checks. Each check names some of the bits and demands that an even number of them be 1. The words that pass all checks are the code. If one bit is wrong, the checks that contain it fail, and the pattern of failures shows which one it was.

The [[classical-linear-codes|Hamming code]] has seven bits and three checks:

- check 1 contains the bits 4, 5, 6, 7,
- check 2 contains the bits 2, 3, 6, 7,
- check 3 contains the bits 1, 3, 5, 7.

Read the results as a binary number, with 1 for a failure. If bit 5 is wrong, checks 1 and 3 fail, and 101 is the number 5. The code points at the error.

## Two sets of checks

For qubits, turn each classical check into a quantum one in two ways. A product of \(Z\) on the named qubits detects bit flips. A product of \(X\) on the named qubits detects phase flips, because a phase flip is a bit flip in the basis \(\ket\pm\).

There is one condition. All checks of a [[stabilizer-codes|stabilizer code]] must commute. Two checks of the same kind always do. A \(Z\) check and an \(X\) check commute only if they have an even number of qubits in common. So the two classical codes must fit together: every \(X\) check has to overlap every \(Z\) check in an even number of places.

If there are \(r_X\) independent \(X\) checks and \(r_Z\) independent \(Z\) checks on \(n\) qubits, the code stores

\[
k = n - r_X - r_Z
\]

logical qubits.

## A worked example

Use the three checks of the Hamming code for both. Do they overlap evenly? Checks 1 and 2 share the bits 6 and 7, checks 1 and 3 share 5 and 7, checks 2 and 3 share 3 and 7. Each check has four bits, so it also overlaps evenly with itself. The condition holds.

The result has seven qubits, six checks and \(k = 7 - 3 - 3 = 1\) logical qubit. It is the [[steane-code|Steane code]].

Let qubit 5 suffer a \(Y\) error, a flip of both bit and phase. The \(Z\) checks see the bit flip and report 101. The \(X\) checks see the phase flip and report 101 too. Both point at qubit 5.

Because the two halves work separately, the code can even correct a bit flip on one qubit and a phase flip on another at the same time. Its distance is 3, so any error on a single qubit is corrected.

It is not the smallest code that does this. Five qubits are enough, but the checks of that code mix \(X\) and \(Z\). The two additional qubits buy a simpler structure.

## What the structure buys

**Simple decoding.** Bit flips and phase flips can be treated as two classical problems, with classical methods. This ignores that a \(Y\) error causes both, and loses a little.

**A simple gate.** Take two blocks of the same CSS code and apply a CNOT from each qubit of the first to the corresponding qubit of the second. The result is a CNOT between the logical qubits. A CNOT carries bit flips forward and phase flips backward, and it never turns one into the other, so the checks of each kind go over into checks of the same kind. Since no gate acts within a block, a single fault causes at most one error in each. Such gates are called [[transversal-gates|transversal]]. In the Steane code, where both sets of checks are the same, the Hadamard gate can be done in this way too.

**Simple preparation and readout.** To read a logical qubit, measure all physical qubits in the same basis. The classical checks can then be applied to the results and remove errors of the readout.

## From lists to surfaces

The condition of even overlap can be satisfied with geometry. Draw a grid with a qubit on every edge. Let each \(Z\) check be the four edges around a square, and each \(X\) check the four edges that meet at a point. A square and a point have either no edge in common or exactly two. So the checks commute, on any surface. This is the [[toric-code|toric code]], and cut out of the plane it becomes the [[surface-code|surface code]].

Good classical codes have checks with few bits. The same is wanted for qubits, but the condition of even overlap makes it hard, since random choices do not satisfy it. For twenty years it was not known whether codes exist that are good in every respect: few qubits in each check, many logical qubits, and a large distance. They were found in 2021. See [[quantum-ldpc-codes|quantum LDPC codes]].

## Where it leads

In [[color-codes|color codes]] the \(X\) and \(Z\) checks act on the same sets of qubits, as in the Steane code, which is the smallest of them. That there are CSS codes with a fixed rate that correct a fixed share of errors was already shown by Calderbank and Shor. See [[good-quantum-codes-exist|good quantum codes]].

The chapter [CSS Codes and Classical Coding Theory](/education/error-correction/04-css-codes.html) of Quantum Error Correction starts from the classical codes.
