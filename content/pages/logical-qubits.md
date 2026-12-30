## When does a group of qubits count as one?

Announcements of quantum computers give two kinds of numbers: physical qubits, of which there may be hundreds or thousands, and logical qubits, of which there are far fewer. A physical qubit is a thing, such as an atom or a small circuit. A logical qubit is a pattern spread over many of them, made so that errors in single ones can be found and repaired. It is what a long algorithm will run on.

## Where the qubit is

Take a [[stabilizer-codes|stabilizer code]] with \(n\) physical qubits. Its checks single out a small part of the whole space, and with \(k\) logical qubits this part has dimension \(2^k\). None of the physical qubits holds the stored information. In a good code, looking at any one of them shows a fair coin, whatever is stored.

To use a logical qubit one needs its gates. A qubit is defined by two operators, \(\bar X\) that flips it and \(\bar Z\) that changes its phase, with \(\bar X\bar Z = -\bar Z\bar X\). In a code they are products of physical gates that commute with all the checks but are not themselves checks. They change the stored state and leave no trace. The smallest number of qubits on which such an operator acts is the [[code-distance|distance]] \(d\) of the code. An accident of this size can change the stored state unnoticed.

## A worked example

The smallest interesting code has four physical qubits, two logical ones and the checks

\[
XXXX \quad\text{and}\quad ZZZZ .
\]

Possible logical operators are

\[
\begin{aligned}
\bar X_1 &= XXII, & \bar Z_1 &= ZIZI, \\
\bar X_2 &= XIXI, & \bar Z_2 &= ZZII .
\end{aligned}
\]

Two products of this kind commute if they meet, with \(X\) against \(Z\), on an even number of qubits. Each operator above meets each check on two qubits, so it commutes. \(\bar X_1\) and \(\bar Z_1\) meet on the first qubit only, so they anticommute, as they should. \(\bar X_1\) and \(\bar Z_2\) meet on two, so the two logical qubits are independent.

The distance is 2. Any single error violates a check, but the check does not say which qubit was hit. The code detects one error and corrects none.

Suppose that each qubit fails with probability 0.1 % in a round. One can throw away every run in which a check reports an error. What passes unnoticed needs two errors, and there are 6 pairs, so the rate is below \(6 \times 10^{-6}\) for each round. This is more than a hundred times better than a bare qubit.

But something is lost: 0.4 % of the runs in each round. After 1000 rounds only

\[
0.996^{1000} \approx 0.018
\]

of the runs are left. For a short demonstration this is acceptable. For a long computation the share that survives shrinks exponentially, and the errors must be corrected and not just reported. That takes a distance of at least 3.

## What makes a good one

A code is worth its cost if larger versions of it have fewer errors. This requires that the parts are better than the [[threshold-theorem|threshold]]. Then every increase of the distance divides the error rate by a certain factor, and one can reach any goal by adding qubits. In 2024 Google showed this for the [[surface-code|surface code]] with distances 3, 5 and 7. Each step divided the error rate by about 2.

An algorithm with \(10^{10}\) operations needs logical error rates of about \(10^{-11}\) or \(10^{-12}\). With physical errors of 0.1 % the surface code needs roughly a thousand physical qubits for each logical one. [[quantum-ldpc-codes|Quantum LDPC codes]] may need ten times fewer.

## How to read a claim

The words "logical qubit" cover very different achievements. A few questions help.

- **What is the distance?** With distance 2 errors are detected, not corrected.
- **Were runs thrown away?** If so, how many? A low error rate among a few selected runs does not scale.
- **Is the error per round, per gate or per run?** The numbers can differ by orders of magnitude.
- **Is the logical qubit better than the best physical one** in the same device? This point is called [[break-even|break-even]].
- **What can be done with it?** Storing a state is the first step. Computing needs [[fault-tolerant-gates|gates between logical qubits]], including at least one of the difficult kind.

A device with many logical qubits of distance 2 and one with a single logical qubit of distance 7 are both progress, towards different parts of the goal.

## Where it leads

Finding errors without disturbing the state is the task of [[syndrome-measurement|syndrome measurement]], and working out what happened is that of [[decoding|decoding]]. [[bosonic-codes|Bosonic codes]] build a first layer of protection into a single oscillator, so that fewer parts are needed.

The chapter [Logical Operators and Code Distance](/education/error-correction/05-logical-operators.html) of Quantum Error Correction explains how to find the operators of a code.
