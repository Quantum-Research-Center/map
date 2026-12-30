## Which quantities can be known together?

In classical physics any two quantities can be known at once. In quantum mechanics some pairs refuse. A particle has no state with both a sharp position and a sharp momentum, and an atom sorted by its spin along \(z\) forgets the result when its spin along \(x\) is measured. Other pairs cause no trouble: the energy of a hydrogen atom and the size of its angular momentum can be listed side by side. What decides?

## The test is the order

Two [[observables|observables]] \(A\) and \(B\) are compatible when measuring one does not disturb the results of the other. Measure \(A\), then \(B\), then \(A\) again: if they are compatible, the third result always repeats the first.

For sharp measurements there is a simple test. The operators must commute, \(AB = BA\).

One direction is quick. If the two share a basis of eigenvectors, both are diagonal in it, and diagonal matrices commute. The other direction takes one step. Let \(A\ket\psi = a\ket\psi\). If \(AB = BA\), then

\[
A\,(B\ket\psi) = B\,(A\ket\psi) = a\,(B\ket\psi) ,
\]

so \(B\) never leads out of the space of states with \(A = a\). Within each such space \(B\) is still a [[hermitian-operators|Hermitian operator]] and has eigenvectors of its own. They are eigenvectors of both.

The [[commutators|commutator]] \([A, B] = AB - BA\) therefore measures the conflict. If it is not zero, the [[uncertainty-relations|uncertainty relations]] limit how sharp both can be in one state.

## Naming a state by its values

One observable often fails to pin down a state, because several states share the same value. A second, compatible one can tell them apart, then a third. When a list of values fits exactly one state, the list is called a complete set of commuting observables, and its values serve as the name of the state.

The orbitals of [[hydrogen-atom|hydrogen]] are named in this way. The energy gives \(n\), the size of the [[angular-momentum|angular momentum]] gives \(l\), and its component along one axis gives \(m\). At \(n = 2\) four orbitals have the same energy, and the pairs \((l, m) = (0,0), (1,-1), (1,0), (1,1)\) separate them. A second component of the angular momentum could not be added, because the components do not commute with each other.

## A worked example

Take two qubits and the observables \(Z \otimes Z\) and \(X \otimes X\). The first asks whether two bits are equal, the second asks the same in the basis \(\ket\pm\). On each single qubit \(X\) and \(Z\) anticommute, \(XZ = -ZX\). For the pair the sign appears twice:

\[
\begin{aligned}
&(X \otimes X)(Z \otimes Z) \\
&\quad = (-1)^2\,(Z \otimes Z)(X \otimes X) .
\end{aligned}
\]

So they are compatible, although their parts are not. Each has the values \(+1\) and \(-1\), each on a space of dimension two. Together they name four states:

- \(+\,+\) is \((\ket{00} + \ket{11})/\sqrt2\)
- \(+\,-\) is \((\ket{00} - \ket{11})/\sqrt2\)
- \(-\,+\) is \((\ket{01} + \ket{10})/\sqrt2\)
- \(-\,-\) is \((\ket{01} - \ket{10})/\sqrt2\)

These are the [[bell-states|Bell states]]. The pair of values says everything about the two qubits together and nothing about either one alone.

Start with \(\ket{00}\) and measure. \(Z \otimes Z\) gives \(+1\) with certainty. \(X \otimes X\) gives \(+1\) or \(-1\) with probability one half each and leaves the first or the second state of the list. Measure \(Z \otimes Z\) again, and it is still \(+1\).

The example also contains a warning. \(Z \otimes I\) is compatible with \(Z \otimes Z\), and \(Z \otimes Z\) with \(X \otimes X\), but \(Z \otimes I\) is not compatible with \(X \otimes X\). Compatibility does not pass along a chain. A quantity can belong to two groups that exclude each other, and the assumption that its value does not depend on the group is what [[contextuality|contextuality]] refutes.

## When the measurements are blurred

Real measurements are not perfectly sharp, and for these, commuting is too strict a test. The right question is whether one device could give both results at once.

Take a spin and blur its two measurements, so that the outcome \(\pm1\) for \(X\) has the operator \(\tfrac12(I \pm \eta X)\), and likewise for \(Z\). With \(\eta = 1\) they are sharp, with \(\eta = 0\) they are coin tosses. The four operators

\[
\tfrac14\Big(I + \tfrac{1}{\sqrt2}(aX + bZ)\Big), \qquad a, b = \pm1 ,
\]

have no negative eigenvalues and add up to \(I\), so they describe one possible measurement with the two results \(a\) and \(b\). Ignore \(b\), and what remains is \(\tfrac12(I + \tfrac{a}{\sqrt2}X)\), the blurred measurement of \(X\) with \(\eta = 1/\sqrt2 \approx 0.71\). The two can be had together at this price, although the operators do not commute. Above this value it is impossible.

## Where it leads

The question of whether incompatible quantities have values all the same is the subject of the [[epr-paradox|EPR paradox]]. A measurement designed to be repeatable is a [[quantum-nondemolition-measurement|nondemolition measurement]]. In practice compatibility saves work: in quantum chemistry on a quantum computer, terms that commute are [[measurement-grouping|measured together]].

The chapter [Observables and Uncertainty](/education/foundations/10-observables.html) of Quantum Foundations treats the sharp case in detail.
