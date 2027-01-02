## How do countless small magnets agree?

A piece of iron is a magnet because an enormous number of tiny magnets inside it point the same way. Each of them feels only its neighbours, and heat shakes all of them. Heat the iron enough and the agreement disappears at a sharp temperature. The Ising model is the simplest system in which this happens: spins that point up or down, and neighbours that prefer to agree.

## The model

Put a spin \(s_i = \pm1\) on each site of a lattice. A configuration has the energy

\[
E = -J\sum_{\langle ij \rangle} s_i s_j ,
\]

where the sum runs over pairs of neighbours and \(J > 0\). Each pair that agrees contributes \(-J\), each pair that disagrees \(+J\). The lowest energy belongs to two configurations, all up and all down. Turning every spin over changes no energy, so nothing in the rule prefers one of them.

At temperature \(T\) each configuration has a probability proportional to \(e^{-E/k_BT}\). Low temperature favours agreement. High temperature favours variety, simply because there are so many more disordered configurations than ordered ones.

## One dimension is not enough

Take a long chain of \(N\) spins, all up, and turn over everything to the right of some point. Only one pair now disagrees, so the cost is \(2J\), however many spins were turned. There are about \(N\) places to do it, which is worth an entropy of \(k_B\ln N\). The change in free energy is

\[
\Delta F = 2J - k_BT\ln N .
\]

For any temperature above zero this is negative once the chain is long enough. Such boundaries appear by themselves and destroy the order. Ising proved in 1925 that his chain is never a magnet, and concluded wrongly that the same holds in higher dimensions.

In two dimensions an island of overturned spins has a boundary whose cost grows with its length. The number of boundaries of length \(\ell\) also grows, by at most a constant factor for each added step. Below some temperature the cost wins, large islands are rare, and the order survives. This is the [[peierls-argument|Peierls argument]]. In 1944 Onsager solved the square lattice exactly and found the transition at \(k_BT_c = 2J/\ln(1 + \sqrt2) \approx 2.269\,J\).

## The quantum version

Replace each \(s_i\) by the operator \(Z_i\), which has the values \(\pm1\), and add a field that pushes the spins sideways:

\[
H = -J\sum_{\langle ij \rangle} Z_i Z_j - Jg\sum_i X_i .
\]

The operator \(X_i\) flips spin \(i\) and does not commute with \(Z_i\). Now the [[hamiltonian|Hamiltonian]] itself contains two wishes that cannot both be met, and temperature is not needed to disturb the order.

- For \(g = 0\) the ground states are all up and all down.
- For very large \(g\) every spin settles in \(\ket+ = (\ket0 + \ket1)/\sqrt2\), and there is a single ground state without order.

Between them, at zero temperature, lies a [[quantum-phase-transitions|quantum phase transition]]. For the infinite chain it can be [[transverse-field-ising-solution|solved exactly]]: the energy needed to create an excitation is

\[
2J\,|1 - g| ,
\]

which vanishes at \(g = 1\). There the spins are correlated over all distances. The order in the chain, hopeless at any temperature above zero, survives in the ground state for all \(g < 1\).

## A worked example

Two spins are enough to see the competition. The Hamiltonian is

\[
H = -J Z_1 Z_2 - Jg\,(X_1 + X_2) .
\]

Use the four [[bell-states|Bell states]]. The term \(Z_1Z_2\) is \(+1\) on \(\ket{\Phi^\pm}\) and \(-1\) on \(\ket{\Psi^\pm}\). The term \(X_1 + X_2\) turns \(\ket{\Phi^+}\) into \(2\ket{\Psi^+}\) and back, and sends the other two to zero. So \(\ket{\Phi^-}\) and \(\ket{\Psi^-}\) have energies \(-J\) and \(+J\), and on the other two

\[
\begin{aligned}
H &= J\begin{pmatrix} -1 & -2g \\ -2g & 1 \end{pmatrix}, \\
E_\pm &= \pm J\sqrt{1 + 4g^2} .
\end{aligned}
\]

The ground state energy is \(-J\sqrt{1 + 4g^2}\), and the next state is \(\ket{\Phi^-}\) at \(-J\). Their distance is

\[
J\big(\sqrt{1 + 4g^2} - 1\big) .
\]

Without the field it is zero: \(\ket{00}\) and \(\ket{11}\) have the same energy. For small \(g\) it is about \(2Jg^2\), because it takes two flips to get from one to the other. For \(g = \tfrac12\) it is \(0.41\,J\).

In an open chain of \(N\) spins it takes \(N\) flips, and the distance becomes tiny. Computed for \(g = \tfrac12\), it falls from \(0.41\,J\) for 2 spins to \(0.095\,J\) for 4, \(0.023\,J\) for 6 and \(0.0015\,J\) for 10. In the limit there are two ground states, up and down, and the system has to choose. For \(g = 1.5\) the distance stays above \(J\) for every length. This is what a phase transition looks like when it is seen from small systems.

## More than magnets

The two values of a spin can stand for any choice between two options, and the couplings for the cost of combining them. If any pair of spins may be coupled, each with a coupling \(J_{ij}\) of its own, finding the lowest energy is as hard as the hardest problems in the class NP. Many problems of scheduling, routing and partition can be written in this form, which is why [[quantum-annealing|quantum annealers]] are built to look for ground states of Ising models.

Near its transition the model also describes systems that seem to have nothing in common with it, such as a liquid and its vapour at the critical point. Close to the transition only the dimension and the symmetry matter. This is called universality.

## Where it leads

A system whose rule has a symmetry that its state does not is an example of [[spontaneous-symmetry-breaking|spontaneous symmetry breaking]]. The [[kramers-wannier-duality|Kramers–Wannier duality]] found the transition temperature before the exact solution was known, by relating high temperatures to low ones.
