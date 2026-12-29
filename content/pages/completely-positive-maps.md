## Which changes of a state are possible at all?

A closed system changes by a unitary. A real system also loses energy, picks up noise, is measured and is thrown away in part. Each of these turns one [[density-operator|density operator]] into another. One might think that every rule of this kind describes something that could happen, as long as it always gives a legal state. That is not so, and the reason is entanglement.

## Two obvious demands

Let \(\Phi\) be the rule, \(\rho \mapsto \Phi(\rho)\).

- **It is linear.** If \(\rho\) is prepared by tossing a coin between two states, the outcome must be the same mixture of the two outcomes.
- **It is positive.** Probabilities after the change must not be negative, so an operator with no negative eigenvalues has to be sent to another of this kind.

If nothing is lost, the trace also stays 1.

## The third demand

The system may be one half of a pair, with the other half lying untouched elsewhere. The rule for the pair is \(\Phi \otimes \mathrm{id}\), and this must give a legal state too, for a partner of any size. A map with this property is called completely positive.

The transpose shows that the demand is a real one. It turns rows into columns:

\[
T : \begin{pmatrix} a & b \\ c & d \end{pmatrix} \mapsto \begin{pmatrix} a & c \\ b & d \end{pmatrix} .
\]

It is linear, keeps the trace, and does not change eigenvalues, so it sends every state to a state. On the [[bloch-sphere|Bloch sphere]] it is the reflection \(y \mapsto -y\). Now apply it to one half of the [[bell-states|Bell state]] \(\ket{\Phi^+} = (\ket{00} + \ket{11})/\sqrt2\):

\[
\ketbra{\Phi^+}{\Phi^+} \mapsto \tfrac12\begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 1 \end{pmatrix} .
\]

The middle block has the eigenvalues \(\pm1\), so with the factor in front the whole has the eigenvalue \(-\tfrac12\). A measurement would have a negative probability. No device can transpose an unknown state.

## One test is enough

It looks as if every partner and every joint state had to be tried. Choi showed in 1975 that a single one decides: a partner of the same dimension, in the maximally entangled state. If \(\Phi \otimes \mathrm{id}\) turns that into an operator without negative eigenvalues, \(\Phi\) is completely positive.

The resulting operator is called the Choi matrix. It contains everything about \(\Phi\), so that a process can be handled as if it were a state. This is the [[choijamiolkowski-isomorphism|Choi–Jamiołkowski isomorphism]].

## Three descriptions of the same thing

For a linear map \(\Phi\) that keeps the trace, the following say the same.

- **It is completely positive.** This is the demand from outside.
- **It has the form** \(\Phi(\rho) = \sum_k K_k\,\rho\,K_k^\dagger\) with \(\sum_kK_k^\dagger K_k = I\). The [[kraus-operators|Kraus operators]] \(K_k\) can be read as the different things that may have happened.
- **It is part of something unitary.** Add an environment in a fixed state, let both evolve by a unitary, and ignore the environment. This is the [[stinespring-dilation|Stinespring dilation]].

That the second implies the first is quickly seen: each term \((K \otimes I)\,\rho\,(K \otimes I)^\dagger\) is positive for every joint \(\rho\), and so is the sum.

The third is the reassuring one. The abstract demand allows exactly what the theory of closed systems already produces for their parts. Nothing is forbidden that could happen, and nothing is allowed that could not.

## A worked example

The transpose is impossible. How close can one come? Mix it with noise: with weight \(q\) transpose, otherwise replace the qubit by a random one,

\[
\Phi_q(\rho) = q\,\rho^T + (1 - q)\,\tfrac12 I .
\]

Apply it to one half of \(\ket{\Phi^+}\). The first part contributes the eigenvalues \(\tfrac12, \tfrac12, \tfrac12, -\tfrac12\), times \(q\). The second gives \(\tfrac14 I\), times \(1 - q\). The smallest eigenvalue is

\[
-\frac q2 + \frac{1-q}4 = \frac{1 - 3q}4 ,
\]

so the map is completely positive exactly for \(q \le \tfrac13\). The best possible device therefore has \(q = \tfrac13\). If the input is pure, its output passes a test for the correct answer with probability

\[
\tfrac13 \cdot 1 + \tfrac23 \cdot \tfrac12 = \tfrac23 .
\]

It can be built by measuring the qubit along a random direction and preparing the transpose of the state that was found. The impossible part has been covered up by noise, just enough of it.

## Where it leads

Completely positive maps that keep the trace are the [[quantum-channels|quantum channels]], among them the [[depolarizing-channel|depolarizing channel]] and [[amplitude-damping|amplitude damping]]. For evolution that is continuous in time and has no memory, the same demand leads to the [[lindblad-equation|Lindblad equation]].

What fails for physical processes is useful in mathematics. Because the transpose is positive but not completely positive, it detects entanglement, in the [[peres-horodecki-criterion|Peres–Horodecki criterion]].

The chapter [Quantum Operations](/education/information/06-quantum-operations.html) of Quantum Information develops channels from the start.
