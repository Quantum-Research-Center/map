## How do you find a hidden rhythm?

A list of numbers may repeat every few places without this being visible at a glance. The Fourier transform makes it visible. It asks, for each frequency, how strongly the list swings at that rate, and a list with a regular beat gives a few high peaks. It is one of the most used procedures in computing. The quantum version does the same to the amplitudes of a state, with far fewer steps, but with a restriction on what can be read from the result.

## The definition

Take \(n\) qubits and number the basis states from \(0\) to \(N - 1\), where \(N = 2^n\). The transform is

\[
F\ket j = \frac1{\sqrt N}\sum_{k=0}^{N-1} e^{2\pi i jk/N}\,\ket k .
\]

All results are equally likely. The number \(j\) is stored in how fast the phase turns as \(k\) increases. For one qubit, \(F\) is the [[hadamard-gate|Hadamard gate]].

It is unitary. The inner product of \(F\ket j\) and \(F\ket{j'}\) is the average of \(e^{2\pi i(j'-j)k/N}\) over all \(k\). For \(j = j'\) this is 1. Otherwise the terms are arrows spread evenly around a circle, and they add up to zero.

## Why it is fast

The result looks as if all qubits were entangled. It is a product:

\[
F\ket j = \bigotimes_{l=1}^{n} \frac{\ket0 + e^{2\pi i j/2^l}\ket1}{\sqrt2} .
\]

The reason is that \(k\) is a sum of its binary digits, so the phase is a product of one factor for each digit. Each qubit carries a phase of its own, and in it whole turns do not count. In the first factor, \(e^{2\pi i j/2} = (-1)^j\) depends only on the last digit of \(j\). The second depends on the last two digits, and so on.

This can be read as a circuit. For each qubit use one Hadamard gate, followed by [[controlled-unitaries|controlled phase gates]] that add the finer digits. The numbers of gates are \(n, n-1, \dots, 1\), so together

\[
\frac{n(n+1)}2 ,
\]

and in the end the order of the qubits is reversed. For \(n = 20\) this makes 210 gates. The classical fast Fourier transform on the same \(2^{20}\) numbers takes about 20 million steps.

Many of the gates turn by tiny angles and can be left out. Coppersmith showed in 1994 that about \(n\log n\) gates give a result that is good enough. This also helps the hardware, which could not make such small rotations precisely.

## What it cannot do

The comparison is not quite fair. The classical transform prints all the numbers. The quantum one leaves them as amplitudes, and a measurement returns a single \(k\), with probability equal to the squared size of its amplitude. Nor is it easy to load a list of a million numbers into a state in the first place. So the quantum transform is no replacement for the classical one in processing sound or images.

It helps when two things come together: the state can be prepared by a short computation, and the question can be answered from a few samples. Finding a period is the prime example.

## A worked example

Take \(n = 3\), so \(N = 8\), and a state that repeats with period 4:

\[
\ket\psi = \frac{\ket1 + \ket5}{\sqrt2} .
\]

Measuring it at once gives 1 or 5. That reveals little, because the starting point, here 1, is unknown and different in each run. Transform first. The amplitude of \(\ket k\) is

\[
\begin{aligned}
&\frac1{\sqrt{16}}\left(e^{2\pi i k/8} + e^{2\pi i\,5k/8}\right) \\
&\quad = \frac{e^{2\pi i k/8}}{4}\left(1 + (-1)^k\right) ,
\end{aligned}
\]

since \(e^{2\pi i\,4k/8} = (-1)^k\). For odd \(k\) the two contributions cancel. For \(k = 0, 2, 4, 6\) they add up, and each has probability \(\left(\tfrac24\right)^2 = \tfrac14\).

The results are the multiples of \(N/4 = 2\). Starting from \((\ket0 + \ket4)/\sqrt2\) or \((\ket3 + \ket7)/\sqrt2\) would change only the phase in front, not the probabilities. The transform has removed the unknown starting point and kept the period. Two or three runs are enough to see that all results are even, and so that the period is \(8/2 = 4\).

In general a state with period \(r\) gives peaks near the multiples of \(N/r\). A long period in the input means a short distance between the peaks, and the other way round, as for position and momentum.

If \(r\) does not divide \(N\), the peaks are not perfectly sharp, but they stay narrow, and the period can still be found.

## Where it leads

Reading a phase with the transform run backwards is [[phase-estimation|phase estimation]], and applied to the powers of a number it leads to [[shors-algorithm|Shor's algorithm]]. The rhythm can be more general than a repetition along a line. For any group there is a Fourier transform that fits it, and the [[hidden-subgroup-problem|hidden subgroup problem]] asks which symmetries it can uncover.

The chapter [Quantum Fourier Transform & Phase Estimation](/education/programming/10-qft-phase-estimation.html#section-10-1) of Quantum Programming builds the circuit in code.
