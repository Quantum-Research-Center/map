## Can two people compute together without trusting each other?

Two millionaires want to know who is richer without telling each other how much they own. Two companies want to find the customers they have in common without showing their lists. In such problems there is no outside enemy. Each side has to be protected from the other. All of them can be solved with one strange little tool, called oblivious transfer.

## The tool

Alice has two messages, \(m_0\) and \(m_1\). Bob chooses one of them, by a bit \(c\). In the end

- Bob knows \(m_c\) and nothing about the other message,
- Alice does not know which one he took.

Imagine a shop with two sealed envelopes that sells exactly one and does not see which. It seems to be of little use. But Kilian showed in 1988 that any computation of two parties with secret inputs can be built from it.

## A worked example

Alice and Bob each have a bit, \(a\) and \(b\), and want to know the product \(ab\) and nothing more. This is the problem of the shy couple: \(a\) and \(b\) say whether each would like to meet the other, and if only one would, the other should not find out.

Let Alice offer the messages

\[
m_0 = 0, \qquad m_1 = a ,
\]

and let Bob choose with \(c = b\).

- If \(b = 0\), he receives 0. This is \(ab\), and he learns nothing about \(a\).
- If \(b = 1\), he receives \(a\), which is again \(ab\).

Alice does not learn \(b\), because she never learns which message was taken. Bob tells her the result. A product of bits is an AND, and together with XOR, which is easy to do in shares, it is enough for every computation.

## A quantum attempt

The oldest idea goes back to Wiesner, around 1970. A single qubit can carry two bits so that the receiver can choose which one to read. Let Alice send one of four states, for the bits \(m_0m_1\), that lie between the two bases:

\[
\begin{aligned}
00 &: \ 22.5^\circ, & 01 &: \ -22.5^\circ, \\
10 &: \ 67.5^\circ, & 11 &: \ 112.5^\circ ,
\end{aligned}
\]

where the angle \(\theta\) means \(\cos\theta\ket0 + \sin\theta\ket1\). If Bob measures in the basis \(\ket0, \ket1\), he gets \(m_0\) with probability \(\cos^2 22.5^\circ \approx 0.854\). If he measures in \(\ket+, \ket-\), he gets \(m_1\) with the same probability. After one measurement the qubit is used up. Alice does not see which he made.

It is almost what was wanted, but not quite. He is wrong in 15 % of the cases, and about the other bit he still knows a little. More careful protocols reduce both with many qubits. They have another weakness. An honest Bob measures at once. A dishonest one stores the qubits, waits for the information that Alice has to send later, and then chooses the best measurement on all of them.

## Why it is impossible

For a time it was hoped that some clever protocol would be secure against everything, as key distribution is. In 1997 Lo showed that there is none. The argument can be told in a few lines.

Let both sides keep everything quantum and postpone all measurements. At the end they share a pure state. That Alice must not know \(c\) means that her part of the state is the same for both choices. But if two pure states of a pair agree on one side, they differ only by an operation on the other side. This is a general fact about [[bipartite-entanglement|entangled states]]. So Bob can play the protocol with \(c = 0\) and read \(m_0\). Because reading a certain result does not disturb the state, he can then apply his operation, turn the state into the one for \(c = 1\), and read \(m_1\) as well.

The better Bob's choice is hidden from Alice, the more he can cheat. A similar argument rules out [[mayers-lo-chau-bit-commitment|bit commitment]], where one side fixes a value and reveals it later.

Key distribution is not affected, because there Alice and Bob trust each other.

## What quantum mechanics can still give

The impossibility holds against an opponent without limits. With a limit on the opponent, quantum mechanics helps.

- **Little memory.** Storing a long stream of arriving photons, even for a second, is beyond present technology. If the opponent can store only a fraction of them, the simple protocol is secure. A better memory built later does not help, since the qubits are gone.
- **Limited computing power.** Without quantum messages, oblivious transfer requires mathematical assumptions of the kind that public-key cryptography uses. In 2021 two groups proved that with quantum messages a weaker assumption is enough: that there are functions easy to compute and hard to invert.

The second result is remarkable in theory. It means that in a quantum world secure computation needs less than in a classical one.

## Where it leads

Both ideas belong to a branch of cryptography that goes beyond keys, together with [[unclonable-cryptography|unclonable cryptography]], where programs or keys cannot be copied. Even one-way functions may be more than is needed, as [[pseudorandom-quantum-states|pseudorandom quantum states]] suggest.

The chapter [Beyond Key Distribution](/education/cryptography/06-beyond-qkd.html) of Quantum Cryptography treats tasks with parties who do not trust each other.
