## What happens to a system when you ask it a question?

Reading a thermometer hardly changes the weather. In quantum mechanics a question changes what it is asked about: a spin found pointing up points up afterwards, whatever its state was before. A rule for measurement must therefore say two things, how likely each answer is and what state is left. The projective measurement is the simplest rule that does both.

## The rule

A measurement with outcomes \(1, \dots, m\) is given by [[projectors|projectors]] \(P_1, \dots, P_m\) onto subspaces that are orthogonal to each other and together fill the whole space, \(\sum_i P_i = I\). For a system in the state \(\ket\psi\):

- **Probability:** outcome \(i\) occurs with probability \(p_i = \bra\psi P_i \ket\psi\). This is the [[born-rule|Born rule]].
- **New state:** after outcome \(i\) the state is \(P_i\ket\psi / \sqrt{p_i}\), the part of \(\ket\psi\) in the \(i\)-th subspace, scaled back to length one.

The probabilities add to 1 because the projectors add to \(I\). For a [[density-operator|density operator]] the same rule reads \(p_i = \operatorname{tr}(\rho P_i)\) and \(\rho \mapsto P_i \rho P_i / p_i\).

If every subspace is a line, spanned by a vector \(\ket{e_i}\), this is a measurement in the basis \(\ket{e_1}, \ket{e_2}, \dots\), and the state left is \(\ket{e_i}\) itself.

## Asking twice

Repeat the measurement at once. The state after outcome \(i\) lies in the \(i\)-th subspace, so \(P_i\) leaves it alone and every other \(P_j\) sends it to zero. The answer is \(i\) again, with certainty. This is what makes it reasonable to say that the system now has the property that was found.

A different measurement in between destroys this certainty. Start with \(\ket0\), measure in the basis \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\), then measure in the basis \(\ket0, \ket1\). Whichever sign was found, the last result is a fair coin, although it would have been 0 for certain without the step in the middle.

## Observables

An [[observables|observable]] attaches a number to each outcome. If outcome \(i\) stands for the value \(a_i\), all the information about the values fits in one Hermitian operator,

\[
A = \sum_i a_i P_i ,
\]

and the average over many runs is \(\sum_i a_i p_i = \bra\psi A \ket\psi\). Conversely, the [[spectral-theorem|spectral theorem]] splits every Hermitian operator on a finite-dimensional space in this way, with one projector for each distinct eigenvalue.

"For each distinct eigenvalue" is important. When an eigenvalue belongs to a subspace of two or more dimensions, the measurement projects onto that whole subspace and does not pick a direction inside it. A superposition inside the subspace survives. The original rule of von Neumann left this case open, and Lüders settled it in 1950.

## A worked example

Two qubits are in the state

\[
\ket\psi = \tfrac15\big(3\ket0 + 4\ket1\big) \otimes \tfrac1{\sqrt2}\big(\ket0 + \ket1\big)
\]

\[
= \tfrac1{5\sqrt2}\big(3\ket{00} + 3\ket{01} + 4\ket{10} + 4\ket{11}\big) .
\]

Ask one question about the pair: are the two bits equal? The projectors are

\[
P_{\text{same}} = \ketbra{00}{00} + \ketbra{11}{11},
\]

\[
P_{\text{diff}} = \ketbra{01}{01} + \ketbra{10}{10} .
\]

The probability of "same" is \((9 + 16)/50 = \tfrac12\), and the states left are

\[
\text{same: } \tfrac15\big(3\ket{00} + 4\ket{11}\big),
\]

\[
\text{different: } \tfrac15\big(3\ket{01} + 4\ket{10}\big) .
\]

Two things have happened. The qubits were independent and are now entangled, although nothing was done except ask a question. And the numbers 3 and 4 are untouched: the answer is a fair coin whatever they are, so it reveals nothing about them.

Compare this with measuring each qubit and then checking whether the results agree. That also says "same" half the time. But it leaves one of \(\ket{00}, \ket{11}\), and the superposition is lost. Both procedures answer the question. The second also answers one that was not asked, and pays for it.

Joint questions of this kind are what quantum error correction is built on. A [[syndrome-measurement|syndrome measurement]] asks whether qubits agree, learns where an error struck, and leaves the encoded information alone.

## How a joint question is asked

To ask only "are they equal?", bring in a third qubit in \(\ket0\). Apply a [[controlled-not-gate|CNOT gate]] from the first qubit to it, then another from the second. It now holds 0 if the two bits are equal and 1 if not. Measuring the third qubit alone carries out the projective measurement on the other two.

This works in general. Any projective measurement can be done by letting the system interact with a second one and measuring that. If the interaction and the second system's starting state are left free, more general measurements appear, the [[povms|POVMs]]. They can have more outcomes than the space has dimensions, and need not give the same answer twice. By [[naimark-dilation-theorem|Naimark's theorem]] each of them is a projective measurement on a larger system, so nothing is missing from the simple rule.

## What the rule does not say

Many real detectors do not leave the state the rule describes. A photon that has been counted has usually been absorbed. The rule describes the ideal case, in which only what the outcome demands is changed.

It also does not explain what a measurement is. Between measurements a closed system changes smoothly and predictably. At a measurement it jumps, at random. When exactly the second rule takes over from the first is the [[measurement-problem|measurement problem]].

## Where it leads

Which measurements can be made together without disturbing each other is the subject of [[compatible-observables|compatible observables]]. Measuring over and over can hold a system still, which is the [[quantum-zeno-effect|quantum Zeno effect]]. Secret keys can be shared because an eavesdropper who measures leaves traces, the idea of [[quantum-key-distribution|quantum key distribution]].

The chapter [Measurement and State Update](/education/foundations/11-state-update.html) of Quantum Foundations asks why the state changes in this way.
