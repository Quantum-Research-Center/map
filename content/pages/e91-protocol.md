## Can the violation of a Bell inequality keep a secret?

A secret is safe if nobody else could have known it. A [[bell-inequalities|Bell inequality]] tests something close to this: whether results could have been fixed in advance. If they could not, nobody can have a list of them. In 1991 Ekert turned this thought into a protocol for [[quantum-key-distribution|key distribution]]. A question about the foundations of physics became a method for keeping messages private.

## The protocol

A source produces entangled pairs in the state \((\ket{01} - \ket{10})/\sqrt2\) and sends one particle to Alice and one to Bob. The source may be anywhere, even in the hands of an opponent.

Each side measures along one of three directions, chosen at random for each pair:

- Alice at \(0^\circ\), \(45^\circ\) or \(90^\circ\),
- Bob at \(45^\circ\), \(90^\circ\) or \(135^\circ\).

Afterwards they announce the directions. There are nine combinations, and they have different uses.

- **Equal directions,** two of the nine. The results are always opposite, so Bob inverts his. These bits form the key.
- **Test directions,** four of the nine: Alice at \(0^\circ\) or \(90^\circ\), Bob at \(45^\circ\) or \(135^\circ\). The results are made public and used for the Bell test.
- The remaining three are dropped.

## A worked example

For this state the average product of the results is \(E = -\cos\theta\), where \(\theta\) is the angle between the directions. The four test combinations give

\[
\begin{aligned}
E(0^\circ, 45^\circ) &= -0.707, \\
E(0^\circ, 135^\circ) &= +0.707, \\
E(90^\circ, 45^\circ) &= -0.707, \\
E(90^\circ, 135^\circ) &= -0.707 .
\end{aligned}
\]

With the sign of the second changed, they add up to \(-2\sqrt2 \approx -2.83\). The size is what counts. Anything above 2 cannot come from results fixed in advance.

Now let Eve measure each particle on its way to Bob and send him another in the state she found. After her measurement the pair is no longer entangled. Each particle has a state of its own, and the sum cannot exceed 2. Alice and Bob see it and throw the key away.

In between, the violation tells how much she can know. Let \(S\) be the size of the sum. Whatever she did, and however the devices work, Eve guesses one of Alice's results with a probability of at most

\[
\tfrac12\left(1 + \sqrt{2 - S^2/4}\,\right) .
\]

For \(S = 2.83\) this is \(\tfrac12\), a blind guess. For \(S = 2.7\) it is 0.71, and for \(S = 2\) it is 1. A small loss of violation already gives her a good deal of knowledge. The key has to be shortened accordingly.

## Why nobody else can know

If two particles are in a perfect entangled state, that state is pure, and a pure state cannot be correlated with anything outside. Entanglement is exclusive. This is called [[monogamy-of-entanglement|monogamy]]: the more strongly Alice's particle is entangled with Bob's, the less it can be with Eve's. A strong Bell violation needs strong entanglement and so leaves nothing for a third party.

It does not matter that Eve may have made the pairs herself. If she had prepared anything other than the right state, the test would show it.

## Is the Bell test needed?

A year later Bennett, Brassard and Mermin pointed out that one can do without it. If Alice and Bob trust their measuring devices, it is enough to measure in two bases and to check that the results agree in both. That protocol is equivalent to [[bb84-protocol|BB84]], and it is what most experiments with entangled pairs use, as it wastes fewer particles.

But Ekert's version contains something more. The Bell test does not ask how the devices work. The bound on Eve's knowledge above uses only the observed numbers. So the devices might be badly made, or even bought from an opponent, provided that they cannot send messages to the outside. Ekert's paper pointed in this direction, and it took until 2007 for the idea to be worked out, under the name of [[device-independent-qkd|device-independent key distribution]]. It was demonstrated in the laboratory in 2022.

The price is high. Almost every particle must be detected, or the violation could be faked by choosing which ones to lose. Over long fibres this is not possible today.

## Over long distances

The advantage of a source that need not be trusted can already be used. In 2020 the Chinese satellite Micius sent entangled photons to two ground stations 1,120 km apart, and they obtained a key. With other satellite methods the satellite knows the key and must be trusted. Here it does not know it.

## Where it leads

Since pairs can be made at a point in between, and entanglement can be passed on from one link to the next, this kind of protocol fits a future network of [[quantum-repeaters|quantum repeaters]]. The same reasoning about results that nobody can know gives [[device-independent-randomness|certified random numbers]].

The chapter [Entanglement and Security Proofs](/education/cryptography/03-entanglement.html) of Quantum Cryptography explains how entanglement is used to prove security.
