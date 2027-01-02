## How do you read a phase?

An eigenstate of a [[unitary-operators|unitary]] \(U\) is left alone by it, apart from a phase:

\[
U\ket u = e^{2\pi i\phi}\,\ket u, \qquad 0 \le \phi < 1 .
\]

The number \(\phi\) can be worth a lot. If \(U\) is the evolution of a molecule for a certain time, \(\phi\) gives its energy. If \(U\) multiplies by a number modulo \(N\), \(\phi\) helps to factor \(N\). But the phase of a state cannot be observed. Phase estimation makes it readable, digit by digit.

## One control qubit

Use \(U\) with a control. The phase then goes to the control qubit, by [[phase-kickback|phase kickback]], and becomes a phase between \(\ket0\) and \(\ket1\). A Hadamard gate and a measurement give 0 with probability \(\cos^2(\pi\phi)\).

This works, but slowly. The probability has to be estimated from many runs, and the error shrinks only as one over the square root of their number. Three more digits cost a million times as many runs.

## Many control qubits

There is a better way. Applying \(U\) twice doubles the phase, applying it \(2^j\) times multiplies it by \(2^j\). In binary, doubling moves the point by one place. If \(\phi = 0.b_1b_2b_3\dots\), then \(2\phi\) has the fractional part \(0.b_2b_3\dots\), and whole turns do not show. Each power of \(U\) brings another digit to the front.

So take \(t\) control qubits, each in \((\ket0 + \ket1)/\sqrt2\), and let the qubit number \(j\) control \(U^{2^j}\), for \(j = 0, \dots, t-1\). With \(T = 2^t\), the controls end up in

\[
\frac{1}{\sqrt T}\sum_{x=0}^{T-1} e^{2\pi i\phi x}\,\ket x .
\]

This is a state whose phase turns at a steady rate, and the [[quantum-fourier-transform|quantum Fourier transform]] produces exactly such states from numbers. Run it backwards. If \(\phi = k/T\) for a whole number \(k\), the result is \(\ket k\) with certainty.

## A worked example

Usually \(\phi\) does not fit on the grid. Take \(\phi = 0.3\) and \(t = 3\), so that \(T = 8\). On the grid, 0.3 lies at \(8 \times 0.3 = 2.4\), between 2 and 3. The probability of the result \(k\) is

\[
p(k) = \frac{1}{T^2}\,\frac{\sin^2\!\big(\pi T(\phi - k/T)\big)}{\sin^2\!\big(\pi(\phi - k/T)\big)} .
\]

For \(k = 2\) this is 0.58, and for \(k = 3\) it is 0.26. The other six results share the remaining 0.16. The best answer, \(2/8 = 0.25\), is the most likely, and the next best, \(3/8 = 0.375\), comes second.

The worst case is a phase halfway between two points. Even then each of the two neighbours has a probability of at least \(4/\pi^2 \approx 0.41\). To be surer, use a few more control qubits than digits needed and ignore the last ones. Three extra qubits bring the chance of failure below 10 %.

## The cost

The powers add up to \(2^t - 1\) uses of \(U\). Each further digit doubles the work, so the error shrinks as one over the total number of uses. This is far better than the square root above, and it is the best that quantum mechanics allows, the [[heisenberg-limit|Heisenberg limit]] of measurement.

It is still a price that grows exponentially with the number of digits. Phase estimation is fast in one of two cases. Either a few digits are enough, as for energies in chemistry. Or \(U^{2^j}\) can be computed directly without repeating \(U\), as in Shor's algorithm.

The number of qubits can be reduced. An iterative version uses a single control qubit again and again, starting with the last digit and correcting the phase for the digits already known.

## When the state is not an eigenstate

One may not know an eigenstate. Any state is a combination of them,

\[
\ket\psi = \sum_u c_u\,\ket u .
\]

The procedure is linear, so each part is joined to its own phase: \(\sum_u c_u\ket{\tilde\phi_u}\ket u\), where \(\tilde\phi_u\) is the estimate for \(\ket u\). The measurement returns the phase of one eigenstate, with probability \(|c_u|^2\), and leaves the target in that state, as far as the digits can tell the phases apart. It is a measurement of the observable that belongs to \(U\).

This decides how useful the method is. To find the lowest energy of a molecule, one needs a starting state in which the ground state has a noticeable share. If \(|c_0|^2 = 0.1\), about ten runs are needed to see it once. If the share is tiny, phase estimation does not help, and preparing a good state is the real problem.

## Where it leads

With multiplication modulo \(N\) as the unitary, phase estimation becomes [[shors-algorithm|Shor's algorithm]]. The [[hhl-algorithm|HHL algorithm]] for linear equations uses it to divide by eigenvalues, and [[amplitude-estimation|amplitude estimation]] to measure a probability with fewer samples. For early machines with noise there are versions with shorter circuits and more runs.

The chapter [Quantum Fourier Transform & Phase Estimation](/education/programming/10-qft-phase-estimation.html#section-10-2) of Quantum Programming runs it in code.
