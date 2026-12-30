## How do you write down what noise does?

A closed system changes by a [[unitary-operators|unitary operator]], one matrix. An open system also interacts with things that nobody watches: stray photons, neighbouring atoms, the walls of the container. It would be hopeless to describe them all. Fortunately only their effect on the system matters, and this can always be written with a few matrices that act on the system alone.

## Where they come from

Let the system be in the state \(\ket\psi\) and the environment in some state \(\ket e\). Together they are closed and evolve by a unitary \(U\). Choose a basis \(\ket k\) of the environment and sort the result by it:

\[
\begin{aligned}
U\,\ket\psi\ket e &= \sum_k \big(K_k\ket\psi\big)\ket k, \\
K_k &= \bra k U \ket e .
\end{aligned}
\]

Each \(K_k\) is an operator on the system alone. If somebody measured the environment and found \(k\), the system would be left in \(K_k\ket\psi\), with a probability equal to the squared length of this vector. Nobody does, so the results have to be mixed:

\[
\Phi(\rho) = \sum_k K_k\,\rho\,K_k^\dagger .
\]

These are the Kraus operators. The probabilities add up to one for every state, which gives the only condition they have to satisfy,

\[
\sum_k K_k^\dagger K_k = I .
\]

The reverse holds too. Any set of matrices that satisfies the condition can arise in this way, from some environment and some \(U\). So the list describes every [[completely-positive-maps|physically possible change]] of a state. For a system of dimension \(d\), never more than \(d^2\) operators are needed: four for a qubit.

## A worked example

An atom in its excited state \(\ket1\) may emit a photon and fall to \(\ket0\). Let the probability of this within a certain time be \(\gamma\). Two things can happen, so there are two operators:

\[
\begin{aligned}
K_0 &= \begin{pmatrix} 1 & 0 \\ 0 & \sqrt{1-\gamma} \end{pmatrix}, \\
K_1 &= \begin{pmatrix} 0 & \sqrt\gamma \\ 0 & 0 \end{pmatrix} .
\end{aligned}
\]

\(K_1\) belongs to "a photon was emitted": it turns \(\ket1\) into \(\ket0\). \(K_0\) belongs to "no photon". The condition holds, since \(K_0^\dagger K_0 + K_1^\dagger K_1\) has the diagonal \(1\) and \((1 - \gamma) + \gamma\).

One might expect that nothing changes when no photon is emitted. Try it on \((\ket0 + \ket1)/\sqrt2\) with \(\gamma = \tfrac12\).

- **Photon.** The probability is \(\tfrac12 \cdot \tfrac12 = \tfrac14\), and the atom is in \(\ket0\).
- **No photon.** The probability is \(\tfrac34\). The state is \((\ket0 + \sqrt{1/2}\,\ket1)/\sqrt2\) before it is scaled back to length one. The probability of finding the atom excited is now \(\tfrac14 / \tfrac34 = \tfrac13\), where it was \(\tfrac12\).

Seeing nothing is information as well. The longer no photon appears, the more likely it is that the atom was in \(\ket0\) from the start.

Averaged over both cases, the atom is excited with probability \(\tfrac34 \cdot \tfrac13 = \tfrac14\), which is half of the initial value, as a decay with \(\gamma = \tfrac12\) should give. This process is called [[amplitude-damping|amplitude damping]].

## The list is not unique

Take a qubit whose phase is flipped with probability \(\tfrac12\). The operators are \(I/\sqrt2\) and \(Z/\sqrt2\). Compare a qubit that is measured in the basis \(\ket0, \ket1\) by someone who does not tell the result. Its operators are the projectors \(\ketbra00\) and \(\ketbra11\). The two stories could not be more different: in one, a random kick; in the other, a careful look. Yet

\[
\begin{aligned}
\ketbra00 &= \frac{1}{\sqrt2}\left(\frac{I}{\sqrt2} + \frac{Z}{\sqrt2}\right), \\
\ketbra11 &= \frac{1}{\sqrt2}\left(\frac{I}{\sqrt2} - \frac{Z}{\sqrt2}\right) ,
\end{aligned}
\]

and both lists give the same channel. Each erases the entries of the density matrix off the diagonal and keeps the others.

This is the general rule. Two lists describe the same channel exactly when one is obtained from the other with the entries of a unitary matrix, after adding zeros to the shorter list if necessary. The matrix is a change of the basis in which the environment is sorted. Since nobody looks at the environment, the choice of its basis cannot matter.

So one should not ask which of the operators "really" happened, unless the environment is in fact observed. Then the question has an answer, and following the results from moment to moment gives a [[quantum-trajectories|quantum trajectory]].

## Where it leads

Common noise has short lists. The [[dephasing-channel|dephasing channel]] uses \(I\) and \(Z\), the [[depolarizing-channel|depolarizing channel]] uses \(I, X, Y\) and \(Z\). Read as a list of possible errors, the operators are the starting point of error correction: the [[knill-laflamme-conditions|Knill–Laflamme conditions]] say which lists can be undone. The picture with an environment, drawn out in full, is the [[stinespring-dilation|Stinespring dilation]].

The chapter [Quantum Channels and Dilations](/education/information-theory/02-quantum-channels.html) of Quantum Information Theory compares the descriptions.
