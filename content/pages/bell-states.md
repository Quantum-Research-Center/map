## What is the simplest thing two qubits can do that one cannot?

Two coins can be prepared so that they always land alike: agree on the result in advance. If that were all, two [[qubits|qubits]] that always give the same answer would be no surprise. The Bell states do more. They give matching answers to many different questions, and there is no list of answers, agreed in advance, that could reproduce them.

## Four states

The best known one is

\[
\ket{\Phi^+} = \frac{\ket{00} + \ket{11}}{\sqrt2} .
\]

It is not a product of a state of the first qubit and a state of the second. A product \((a\ket0 + b\ket1)(c\ket0 + d\ket1)\) would need \(ad = 0\) and \(bc = 0\), and then \(ac\) or \(bd\) is zero too, although both should be \(1/\sqrt2\). The state is [[bipartite-entanglement|entangled]].

Changing the sign, flipping one of the qubits, or doing both gives three more:

\[
\begin{aligned}
\ket{\Phi^-} &= \frac{\ket{00} - \ket{11}}{\sqrt2}, \\
\ket{\Psi^\pm} &= \frac{\ket{01} \pm \ket{10}}{\sqrt2} .
\end{aligned}
\]

The four are orthogonal to each other and have length one. The space of two qubits has four dimensions, so they form a basis of it.

## Certain together, random alone

Measure both qubits of \(\ket{\Phi^+}\) in the basis \(\ket0, \ket1\). The results are 00 or 11, each with probability \(\tfrac12\). Each qubit alone is a fair coin, and the two always agree.

Now use the basis \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\) instead. Writing the state in that basis gives

\[
\ket{\Phi^+} = \frac{\ket{++} + \ket{--}}{\sqrt2},
\]

so the answers agree again. A pair of coins prepared as "both 0 or both 1" would fail this second test half the time.

One qubit alone is random in every basis, not only in these two. The pair as a whole is in a definite pure state, about which there is nothing more to know, while each part on its own has no definite state at all. This is what "maximally entangled" means. It also shows why a Bell pair cannot send a message: whatever is done to one qubit, the other alone remains a fair coin.

## Made and told apart

A [[quantum-circuits|circuit]] of two gates makes a Bell state from \(\ket{00}\). A Hadamard gate on the first qubit gives \((\ket{00} + \ket{10})/\sqrt2\), and a [[controlled-not-gate|CNOT gate]] then flips the second qubit where the first is 1. Started from \(\ket{01}\), \(\ket{10}\) and \(\ket{11}\), the same circuit makes \(\ket{\Psi^+}\), \(\ket{\Phi^-}\) and \(\ket{\Psi^-}\).

Run backwards, the circuit turns the four Bell states into the four strings of two bits, so measuring its output tells which of them was there. This is the Bell measurement.

## One hand is enough

The step from one Bell state to another needs access to one qubit only. Let \(X\) swap \(\ket0\) and \(\ket1\), and let \(Z\) change the sign of \(\ket1\). Acting on the first qubit of \(\ket{\Phi^+}\),

- doing nothing leaves \(\ket{\Phi^+}\),
- \(Z\) gives \(\ket{\Phi^-}\),
- \(X\) gives \(\ket{\Psi^+}\),
- \(X\) followed by \(Z\) gives \(\ket{\Psi^-}\), up to an overall sign.

Four perfectly distinguishable states are reached by touching one qubit, although a single qubit has only two such states of its own. If the other half was sent ahead, one qubit now carries two bits. This is [[superdense-coding|superdense coding]], and [[quantum-teleportation|teleportation]] uses the same fact in the opposite direction.

## A worked example

Two people, Alice and Bob, share \(\ket{\Phi^+}\). Each picks an angle and measures in the basis

\[
\begin{aligned}
\ket{a} &= \cos a\,\ket0 + \sin a\,\ket1, \\
\ket{a^\perp} &= -\sin a\,\ket0 + \cos a\,\ket1 .
\end{aligned}
\]

If Alice uses \(a\) and Bob uses \(b\), the amplitude for both to find the first vector is \((\cos a \cos b + \sin a \sin b)/\sqrt2 = \cos(a - b)/\sqrt2\). The amplitude for both to find the second is the same. So their answers agree with probability

\[
P_{\text{same}} = \cos^2(a - b) .
\]

At equal angles they always agree. Now allow three angles, \(0°\), \(30°\) and \(60°\).

- At angles \(30°\) apart, they disagree with probability \(1 - \tfrac34 = \tfrac14\).
- At angles \(60°\) apart, they disagree with probability \(1 - \tfrac14 = \tfrac34\).

Suppose the answers had been agreed in advance. Since the two always agree at equal angles, both qubits must carry the same list of three answers, one for each angle. If the answers for \(0°\) and \(60°\) differ, then the answer for \(30°\) differs from at least one of them. So the disagreement between \(0°\) and \(60°\) can be at most \(\tfrac14 + \tfrac14 = \tfrac12\). Quantum mechanics gives \(\tfrac34\).

No list does it, as long as the choice of angle on one side cannot influence the answer on the other. This is a [[bell-inequalities|Bell inequality]], and experiments side with quantum mechanics.

## Where it leads

Bell pairs are the standard currency of [[bipartite-entanglement|entanglement]]: other entangled states are valued by how many Bell pairs they can be turned into, by [[entanglement-distillation|distillation]], or can be made from. Networks are built to deliver them over long distances, and [[entanglement-swapping|entanglement swapping]] joins two short pairs into a long one. With three or more qubits the family continues with the [[ghz-states|GHZ states]].

The chapter [Entanglement and Nonlocality](/education/foundations/13-entanglement.html) of Quantum Foundations develops the subject from the start.
