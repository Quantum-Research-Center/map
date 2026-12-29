## What is the smallest thing a quantum computer can store?

A classical bit is any system with two states that can be told apart: a switch, a magnetised spot on a disk, a voltage that is high or low. Nothing else about the system matters, and that is why the same program runs on all of them. The quantum version asks for the same thing, two states that can be told apart with certainty, and calls them \(\ket0\) and \(\ket1\). Quantum mechanics then supplies more than was asked for: every [[superposition|superposition]] of the two is a state as well.

## The states of one qubit

A pure state of a qubit is

\[
\ket\psi = \alpha\ket0 + \beta\ket1, \qquad |\alpha|^2 + |\beta|^2 = 1,
\]

with complex numbers \(\alpha\) and \(\beta\). Measuring in the basis \(\ket0, \ket1\) gives 0 with probability \(|\alpha|^2\) and 1 with probability \(|\beta|^2\), by the [[born-rule|Born rule]], and leaves the qubit in the state that was found.

Two complex numbers are four real ones, but not all four matter. The condition on the length removes one, and a phase common to both amplitudes changes no probability and removes another. Two angles are left:

\[
\ket\psi = \cos\tfrac\theta2\,\ket0 + e^{i\varphi}\sin\tfrac\theta2\,\ket1 .
\]

They fix a point on a sphere, the [[bloch-sphere|Bloch sphere]]: \(\theta\) is its angle from the north pole and \(\varphi\) its longitude. The poles are \(\ket0\) and \(\ket1\), and orthogonal states always sit at opposite points.

## More than a random bit

The states \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\) both give 0 or 1 with probability \(\tfrac12\). It is tempting to read them as a bit whose value is merely unknown. They are not. Measured in the basis \(\ket+, \ket-\), the first always gives \(+\) and the second always gives \(-\), whereas a bit that is secretly 0 or secretly 1 would give \(+\) half the time. The relative phase \(\varphi\), invisible in one basis, decides the outcome in another.

## How much fits in a qubit?

Two angles can be specified to any number of digits, so it seems that a qubit could store a whole library. It could be prepared that way, but not read. One measurement returns one of two answers and replaces the state, so the angles are gone. Nor can the qubit be copied first and measured many times, by the [[no-cloning-theorem|no-cloning theorem]].

[[holevo-bound|Holevo's bound]] makes this precise: a qubit sent on its own delivers at most one bit of information, however it was prepared and however it is measured. The angles act on the probabilities of outcomes. They are not data that can be looked up.

## Many qubits

The joint states of \(n\) qubits live in the [[tensor-product|tensor product]] of their spaces. It has one basis state for each string of \(n\) bits, so a general state is

\[
\ket\Psi = \sum_{x \in \{0,1\}^n} c_x \ket x ,
\]

with \(2^n\) amplitudes. If each qubit had a state of its own, \(2n\) angles would describe them all. Most joint states are not of that kind: they are entangled, and no list of separate states describes them.

For 50 qubits there are about \(1.1 \times 10^{15}\) amplitudes, or 18 petabytes at 16 bytes each. This is why direct simulation on an ordinary computer soon fails. It does not mean that a quantum computer hands over \(2^n\) results at once, since measuring \(n\) qubits returns only \(n\) bits. An algorithm has to arrange for the amplitudes of wrong answers to cancel before the measurement.

## A worked example

Take

\[
\ket\psi = \tfrac35\ket0 + \tfrac{4i}5\ket1 .
\]

Measured in the basis \(\ket0, \ket1\), it gives 0 with probability \(\tfrac9{25}\) and 1 with probability \(\tfrac{16}{25}\).

In the basis \(\ket\pm\), the amplitude of \(+\) is \((3 + 4i)/5\sqrt2\), and its squared modulus is \(25/50 = \tfrac12\). The outcome is a fair coin.

In the basis \(\ket{\pm i} = (\ket0 \pm i\ket1)/\sqrt2\), the amplitude of \(+i\) is \(\tfrac1{\sqrt2}\big(\tfrac35 + (-i)\tfrac{4i}5\big) = \tfrac{7}{5\sqrt2}\), so the probability is \(\tfrac{49}{50}\).

On the sphere the state is the point with coordinates \((0, \tfrac{24}{25}, -\tfrac7{25})\). Each coordinate is the difference of the two probabilities along one axis: \(\tfrac12 - \tfrac12\), then \(\tfrac{49}{50} - \tfrac1{50}\), then \(\tfrac9{25} - \tfrac{16}{25}\). The squares add to 1, as they must for a pure state. Three different measurements, each repeated on freshly prepared copies, therefore locate the point.

## What makes a real system a qubit

Hardly any system in a laboratory has only two states. An atom has many energy levels, and even an electron, whose spin has exactly two, can also move. Two states are chosen, and part of the work is to keep the system in those two. The two levels must be prepared, turned into any superposition and measured reliably, and they must hold their relative phase for much longer than one operation takes. [[superconducting-qubits|Superconducting circuits]], [[trapped-ion-qubits|trapped ions]], [[neutral-atom-qubits|neutral atoms]], [[photonic-qubits|photons]] and [[semiconductor-spin-qubits|electron spins]] meet these demands in different ways, and none is best at all of them.

## Where it leads

Unitary operations on a few qubits at a time are quantum gates, and a sequence of gates and measurements is a [[quantum-circuits|quantum circuit]]. Two qubits are enough for the [[bell-states|Bell states]], the simplest entangled states. Systems with more than two levels are [[qudits|qudits]].

The chapter [The Qubit](/education/foundations/07-the-qubit.html) of Quantum Foundations derives the qubit's state space, and [Qubit States](/education/qubit-mechanics/05-qubit-states.html) in Qubit Mechanics gives practice with it.
