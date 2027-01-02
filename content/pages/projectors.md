## How do you ask a state a yes–no question?

Is the atom in one of its two lowest levels? Is the photon in this half of the box? Such a question has two answers, and quantum mechanics has to say how likely each one is and what the state is afterwards. The states that answer yes with certainty form a subspace: if two states both surely answer yes, so does every superposition of them. So a yes–no question is a subspace, and asking it means comparing a state with that subspace. The operator that makes the comparison is a projector.

## Splitting a state in two

Let \(S\) be the subspace of the yes answers. Every state splits in exactly one way into a part inside \(S\) and a part orthogonal to all of \(S\):

\[
\ket\psi = \ket{\psi_S} + \ket{\psi_\perp}, \qquad \braket{\psi_S}{\psi_\perp} = 0 .
\]

The projector \(P\) onto \(S\) is the map that keeps the first part, \(P\ket\psi = \ket{\psi_S}\). With an orthonormal basis \(\ket{e_1}, \dots, \ket{e_r}\) of \(S\), each component is an [[inner-product|inner product]], so

\[
P = \sum_{i=1}^{r} \ketbra{e_i}{e_i} .
\]

The basis is only a tool: any other orthonormal basis of the same subspace gives the same \(P\). And \(P\ket\psi\) is the vector of \(S\) closest to \(\ket\psi\), because going to any other vector of \(S\) adds a step at right angles to \(\ket{\psi_\perp}\), which only lengthens the distance.

## Two properties that say everything

- **Asking twice changes nothing:** \(P^2 = P\). The part inside \(S\) is already inside, so projecting it again leaves it alone.
- **The rest is orthogonal:** \(P^\dagger = P\). This is what makes the split a split at right angles.

The converse holds too. If an operator satisfies both, it is the projector onto its range: \(P\ket\psi\) is unchanged by \(P\), and for every \(\ket\phi\)

\[
\begin{aligned}
\braket{P\phi}{\psi - P\psi} &= \bra\phi P(I - P) \ket\psi \\
&= \bra\phi (P - P^2) \ket\psi = 0,
\end{aligned}
\]

so what is left over is orthogonal to the range.

The second property is easy to overlook, and it matters. The operator \(B = \begin{pmatrix} 1 & 1 \\ 0 & 0 \end{pmatrix}\) satisfies \(B^2 = B\), but it is not equal to its adjoint. It sends \(\ket+ = (\ket0 + \ket1)/\sqrt2\) to \(\sqrt2\,\ket0\), whose squared length is 2. If squared lengths are to be probabilities, \(B\) cannot be a question: it projects along a slanted direction, and a slanted shadow can be longer than the object.

## The answer and its probability

The probability of yes is the squared length of the part inside \(S\). Using both properties,

\[
p_{\text{yes}} = \|P\psi\|^2 = \bra\psi P^\dagger P \ket\psi = \bra\psi P \ket\psi .
\]

Since the two parts are orthogonal, \(\|\psi_S\|^2 + \|\psi_\perp\|^2 = 1\), so this number is never above 1, and the probability of no is \(\bra\psi (I - P) \ket\psi\). The operator \(I - P\) is itself a projector, the one onto the states that surely answer no. After a yes the state is the part that was kept, scaled back to length one: \(P\ket\psi / \sqrt{p_{\text{yes}}}\).

The eigenvalues of \(P\) are 1 on \(S\) and 0 on its complement, the two answers written as numbers. Their sum, the trace of \(P\), is the dimension of \(S\).

## Several questions at once

A measurement with outcomes \(1, \dots, m\) is a set of projectors \(P_1, \dots, P_m\) with

\[
P_j P_k = 0 \ \text{ for } j \ne k, \qquad \sum_k P_k = I .
\]

The first condition says that outcomes exclude each other, the second that one of them always happens; then the probabilities \(\bra\psi P_k \ket\psi\) add to 1. An outcome whose subspace has more than one dimension leaves a superposition inside that subspace untouched, which is why the subspace must be projected onto as a whole, and not one basis vector at a time.

Two different questions can be asked in either order with the same result only if their projectors commute. In that case \(PQ\) is again a projector, onto the states that answer yes to both. If they do not commute, "yes to both" has no operator of its own, and the order counts.

## A worked example

Take a system with three levels \(\ket1, \ket2, \ket3\) in the state \(\ket\psi = \tfrac13(2\ket1 + 2\ket2 + \ket3)\), of length one because \(4 + 4 + 1 = 9\). Let \(P\) project onto the plane spanned by \(\ket1\) and \((\ket2 + \ket3)/\sqrt2\):

\[
\begin{aligned}
P &= \begin{pmatrix} 1 & 0 & 0 \\ 0 & \tfrac12 & \tfrac12 \\ 0 & \tfrac12 & \tfrac12 \end{pmatrix}, \\
P\ket\psi &= \tfrac13\big(2\ket1 + \tfrac32\ket2 + \tfrac32\ket3\big) .
\end{aligned}
\]

The probability of yes is \(\tfrac19\big(4 + \tfrac94 + \tfrac94\big) = \tfrac{17}{18}\), and the state after a yes is \((4\ket1 + 3\ket2 + 3\ket3)/\sqrt{34}\).

Now ask a second question, \(Q = \ketbra{2}{2}\): is the system in level 2? After the yes to \(P\) the probability is \(9/34\), so the probability of yes to \(P\) and then yes to \(Q\) is \(\tfrac{17}{18}\cdot\tfrac{9}{34} = \tfrac14\).

Ask in the other order. \(Q\) gives yes with probability \(\tfrac49\) and leaves \(\ket2\), which then passes \(P\) with probability \(\tfrac12\), so the probability of two yeses is \(\tfrac29\). The two orders disagree, \(\tfrac14\) against \(\tfrac29\), because \(PQ \ne QP\).

## Where it leads

A set of projectors that covers every outcome is a [[projective-measurement|projective measurement]], and attaching a number to each outcome gives an observable; the [[spectral-theorem|spectral theorem]] says that in finite dimension every Hermitian operator arises this way. A pure state is itself a projector, \(\ketbra{\psi}{\psi}\), and averaging such projectors over an uncertain preparation gives the [[density-operator|density operator]].

Reading projectors as propositions leads to [[quantum-logic|quantum logic]], where "and" and "or" stop obeying the classical rules as soon as the questions do not commute. The [[kochenspecker-theorem|Kochen–Specker theorem]] shows how far this goes: there are finite sets of projectors to which no one can assign answers in advance, one yes for each complete measurement, whatever the state.

The [Measurement and State Update](/education/foundations/11-state-update.html) chapter of Quantum Foundations develops the rule for the state after a measurement.
