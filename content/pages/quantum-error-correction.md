## How can faulty parts make a reliable computer?

A good quantum gate today fails about once in a thousand uses. The algorithms that would be most useful, such as [[shors-algorithm|factoring large numbers]], need billions of gates. Better hardware will help, but nobody expects to close such a gap by engineering alone. Quantum error correction closes it in another way. It spreads the information over many qubits, looks for damage again and again, and repairs it faster than it builds up.

## Three reasons why it should not work

When this was first proposed, there were good reasons to think it impossible.

- **Copies are forbidden.** A classical bit is protected by storing it several times. The [[no-cloning-theorem|no-cloning theorem]] rules this out for an unknown state.
- **Looking destroys.** To find an error one has to measure, and a measurement disturbs a superposition.
- **Errors are continuous.** A qubit can be turned by any small angle. Small errors might add up without ever being noticed.

## How each is overcome

**Entangle instead of copying.** The state \(\alpha\ket0 + \beta\ket1\) is stored as \(\alpha\ket{000} + \beta\ket{111}\). These are not three copies. No single qubit contains the state, only the three together. In 1995 Shor combined this idea with its counterpart for phases in the first code that corrects any error on one qubit. It uses nine.

**Ask only about differences.** Measure whether neighbouring qubits are equal, not what they are. The answers, called the [[syndrome-measurement|syndrome]], show which qubit was flipped, and are the same whatever \(\alpha\) and \(\beta\) are.

**Let the measurement decide.** After a small rotation the state is a combination of "no error" and "full error". The syndrome measurement picks one of the two. Most often the error is gone, and otherwise it is a definite flip that can be undone. It is enough to correct a few discrete errors.

Which errors a code can handle is settled by the [[knill-laflamme-conditions|Knill–Laflamme conditions]]. They say, in short, that a state can be recovered exactly when its surroundings have learned nothing about it.

## The threshold

Correction needs gates and measurements, and these fail as well. More qubits mean more places where something can go wrong. Whether the effort pays depends on how good the parts are.

If the physical error rate \(p\) is below a certain value \(p_\mathrm{th}\), a larger code is a better one, and the errors of the stored qubit can be made as rare as one likes. Above it, a larger code makes things worse. That such a value exists is the [[threshold-theorem|threshold theorem]]. For the [[surface-code|surface code]] it is close to 1 %.

## A worked example

For the surface code a common rule of thumb is

\[
p_L \approx 0.1\left(\frac{p}{p_\mathrm{th}}\right)^{(d+1)/2} ,
\]

where \(p_L\) is the error rate of the stored qubit in each round of correction and \(d\) is the [[code-distance|distance]] of the code. A patch uses \(2d^2 - 1\) physical qubits, those for the checks included. Take \(p_\mathrm{th} = 1\,\%\) and \(p = 0.1\,\%\), so that the ratio is \(\tfrac1{10}\). Then

- \(d = 3\): 17 qubits, \(p_L \approx 10^{-3}\), no better than a bare qubit;
- \(d = 11\): 241 qubits, \(p_L \approx 10^{-7}\);
- \(d = 21\): 881 qubits, \(p_L \approx 10^{-12}\).

Each step from \(d\) to \(d + 2\) reduces the errors tenfold, while the number of qubits grows slowly. This is the bargain: a polynomial cost for an exponential gain.

It also shows what better parts are worth. With \(p = 0.5\,\%\), also below the threshold, the ratio is \(\tfrac12\). To reach \(10^{-12}\) one now needs \((d + 1)/2 \approx 37\), so \(d = 73\) and more than 10,000 qubits for a single logical one.

## What the subject consists of

- **Codes.** [[stabilizer-codes|Stabilizer codes]] are the common language. The surface code needs only neighbouring qubits on a chip. [[quantum-ldpc-codes|Quantum LDPC codes]] store more in the same space but need longer connections. [[bosonic-codes|Bosonic codes]] use the many levels of an oscillator in place of many qubits.
- **Decoding.** The syndrome is a set of clues, and a classical computer has to find the likely cause, for a superconducting chip about once in a microsecond. This is [[decoding|decoding]].
- **Computing on protected data.** The gates must act on the encoded state without spreading errors, which is [[fault-tolerance|fault tolerance]]. No code allows a complete set of gates in the simplest way, by acting on each qubit separately. This is the [[eastin-knill-theorem|Eastin–Knill theorem]], and [[magic-states|magic states]] are the usual way around it.

## Where it stands

For a long time, larger codes made things worse in experiments, because the parts were not good enough. In 2024 a group at Google passed the turning point with a surface code on a superconducting chip: each step to a larger code, up to distance 7, cut the error rate by about half. [[below-threshold-experiment|This experiment]] protected a single stored qubit. Running a long algorithm on many of them is the task ahead.

## Where it leads

A first path into the subject goes through stabilizer codes, the surface code and decoding to [[logical-qubits|logical qubits]]. The ideas also reach beyond computing. A phase of matter with [[topological-order|topological order]] is a code realised by nature.

The course [Quantum Error Correction](/education/error-correction/index.html) starts from a single protected qubit and ends with thresholds and costs.
