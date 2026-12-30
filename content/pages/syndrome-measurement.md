## How do you ask a question without hearing the answer to another?

A quantum code can tell whether an error has occurred, if one measures its checks. A check is a joint property of several qubits, for example whether two of them are equal. It must be measured in a way that reveals this property and nothing else. If the values of the single qubits came out as well, the stored superposition would be destroyed. The device that manages this is an extra qubit.

## One check, one extra qubit

To compare two qubits, bring in a third one, called the ancilla, in the state \(\ket0\). Apply a [[controlled-not-gate|CNOT gate]] from the first qubit to the ancilla, and another from the second. On basis states

\[
\ket{a, b}\ket0 \mapsto \ket{a, b}\ket{a \oplus b} .
\]

The ancilla is flipped once for every 1 among the two. In the end it shows whether they differ. Measure it, and only this is learned. For a superposition of equal states,

\[
\big(\alpha\ket{00} + \beta\ket{11}\big)\ket0 \mapsto \big(\alpha\ket{00} + \beta\ket{11}\big)\ket0 ,
\]

both parts give the same answer, so the ancilla is not entangled with them and measuring it does no harm.

For any check \(S\) with values \(\pm1\) there is a general recipe. Prepare the ancilla in \(\ket+\), apply \(S\) controlled by the ancilla, then a Hadamard gate, and measure. The result 0 leaves the part of the state with \(S = +1\), and 1 the part with \(S = -1\). For a product such as \(XXXX\), the controlled operation is simply four two-qubit gates, one after another.

This is also the step that makes errors discrete. After a slight rotation the state is a superposition of "unharmed" and "flipped". The measurement chooses one of them.

## A worked example

The ancilla, the gates and the measurement can fail too. A single reading cannot be trusted, so the checks are repeated, again and again, and compared in time.

Look at one check over five rounds. It normally gives 0.

- The readings 0, 0, 1, 0, 0 show a single deviation. Most likely the reading was wrong, and the qubits are fine.
- The readings 0, 0, 1, 1, 1 show a lasting change. Most likely a qubit was flipped before the third round.

What carries the information is not the value but the change from one round to the next. In the first case there are two changes, at rounds 3 and 4. In the second there is one, at round 3. A change is called a detection event. A wrong reading causes two events that are neighbours in time. A flipped qubit causes events that are neighbours in space, one at each of the two checks that touch it.

Suppose that a reading is wrong with probability 1 %. Taking the majority of three readings gives a wrong answer only if two or more are wrong:

\[
3 \times 0.01^2 \approx 0.03\,\% .
\]

For a code of distance \(d\) one usually looks at about \(d\) rounds together, so that errors in time are suppressed as well as errors in space.

## One fault must stay one

There is a more dangerous problem. The ancilla touches several data qubits in turn. If it suffers an error in the middle, the remaining gates carry the error on.

Consider the check \(XXXX\). The ancilla controls four CNOT gates, one on each data qubit. If it is flipped after the second gate, the last two gates act wrongly, and two data qubits are flipped. One fault has caused two errors, and a code that corrects only one is defeated. This is called a hook error.

There are several ways out.

- **Shor's method** uses four ancillas in the state \((\ket{0000} + \ket{1111})/\sqrt2\), one for each data qubit. An error on one of them reaches only one data qubit. The state has to be checked before use.
- **Steane's method** uses a whole encoded block as the ancilla.
- **Flag qubits** are one more ancilla that reports when an error of the dangerous kind has happened. See [[flag-qubits|flag qubits]].
- **A clever order.** In the surface code it is enough to choose the order of the four gates so that the two errors do not lie along the direction in which the code is weak. This costs nothing, and it is what most experiments do.

## In real devices

In a surface code, about half of the qubits are ancillas. A round on a superconducting chip takes about a microsecond, on trapped ions and atoms a millisecond or so. The readout is often the slowest and least accurate part. While the ancillas are being measured, the data qubits wait and decay.

The gates sometimes put a qubit into a third state that does not belong to the code. The checks then give confusing answers for many rounds. This is [[leakage|leakage]], and it has to be removed by special steps.

## Where it leads

The stream of detection events goes to a classical computer, which works out what most likely happened. This is [[decoding|decoding]]. [[floquet-codes|Floquet codes]] replace the large checks by a changing sequence of measurements on pairs. With certain codes a single round suffices, which is called [[single-shot-error-correction|single-shot error correction]].

The chapter [Syndrome Extraction and Decoding](/education/error-correction/06-syndromes-and-decoding.html) of Quantum Error Correction builds the circuits.
