## Given the traces, what happened?

A quantum computer with error correction produces a stream of reports. Each says that some check changed its value at some moment. The reports do not say what caused the change. Finding the most likely cause is the job of the decoder, an ordinary program on an ordinary computer. It must be right nearly always, and it must be fast.

## A detective's problem

An error leaves traces only at the ends of a chain. If two neighbouring qubits are both flipped, the check between them sees two flips, which cancel. Only the checks at the two ends of the damaged stretch report anything.

So several different errors have the same [[syndrome-measurement|syndrome]]. The decoder has to choose. It does not have to find the true error. If its guess and the true error differ by a product of checks, the repaired state is right all the same. The guess is wrong only if the two together form a [[logical-operators|logical operator]], a chain that runs all the way across the code.

## A worked example

Take five qubits in a row, storing \(\alpha\ket{00000} + \beta\ket{11111}\), with four checks between neighbours. Each qubit is flipped with probability \(p = 1\,\%\).

The checks 1 and 3 report. Which flips fit?

- Qubits 2 and 3, the stretch between the two checks. The probability is about \(p^2 = 10^{-4}\).
- Qubits 1, 4 and 5, everything else. The probability is about \(p^3 = 10^{-6}\).

There is no other possibility, since any two errors with the same syndrome differ by a flip of all five. The first is about 100 times more likely, so the decoder flips the qubits 2 and 3. It is wrong in about one of a hundred such cases.

Overall the decoder fails when three or more qubits are flipped, which has the probability

\[
\binom53 p^3 \approx 10 \times 10^{-6} = 10^{-5} .
\]

A bare qubit fails with probability \(10^{-2}\).

It is convenient to turn products into sums. Give each flip the weight \(\ln\frac{1-p}{p}\), here 4.6. The most likely explanation is the one with the smallest total weight. Qubits that are known to be unreliable get a smaller weight, and the decoder will suspect them first.

## Matching

In the [[surface-code|surface code]] checks lie on a surface, and the rounds of measurement add time as a third dimension. The events are points in this space. Each chain of errors joins two points, or a point and the edge.

To find the lightest set of chains, one has to pair up the points so that the total length is as small as possible. This problem is called minimum-weight perfect matching, and a fast method for it has been known since 1965. The [[mwpm-decoder|matching decoder]] is the standard. For the errors that occur in practice, most points are close to their partners, and modern programs exploit this and handle millions of events in a second.

Matching is not perfect. A \(Y\) error sets off both kinds of checks, and matching treats the two separately and misses the connection. It also looks for the single most likely error, whereas one should add up the probabilities of all errors that need the same repair. Doing this exactly is [[optimal-decoding-hard|very hard in general]]. Several methods come closer: [[tensor-network-decoder|tensor networks]], and [[neural-network-decoders|neural networks]] trained on data from the device itself. The [[union-find-decoder|union-find decoder]] goes the other way and gives up a little accuracy for speed and simplicity.

## Why speed matters

A superconducting chip delivers a new round about every microsecond. If the decoder is slower, the unread data pile up.

For merely storing a qubit this would not matter, since everything could be worked out at the end. In a computation it does. At certain gates the next step depends on the decoded result, so the computer has to wait. While it waits, more rounds are measured, and these must be decoded at the next such gate.

Say that decoding takes 1.1 times as long as producing the data. Then each wait is 1.1 times as long as the previous one. After 100 such gates it has grown by

\[
1.1^{100} \approx 14{,}000 .
\]

An algorithm with billions of these gates would never end. If the factor is below 1, the waits stay short. So there is a strict limit: the decoder must keep up on average. It can do this by working on many pieces of the data at the same time.

## How good is it?

The quality of the decoder is part of the quality of the machine. With a better one the same hardware has a higher [[threshold-theorem|threshold]] and needs fewer qubits. For the surface code with random flips and perfect measurements, matching tolerates 10.3 % errors and the best possible decoder 10.9 %. With faulty measurements and gates both fall to about 1 % or less.

## Where it leads

Corrections need not be applied to the qubits at all. It is enough to remember them and to reinterpret later results, which is called a [[pauli-frame|Pauli frame]]. When logical qubits interact, their errors have to be decoded together, the subject of [[correlated-decoding|correlated decoding]]. For [[quantum-ldpc-codes|quantum LDPC codes]] matching does not apply, and good fast decoders are still being sought.

The chapter [Syndrome Extraction and Decoding](/education/error-correction/06-syndromes-and-decoding.html) of Quantum Error Correction works through decoders step by step.
