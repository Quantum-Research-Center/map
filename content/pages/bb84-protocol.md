## How do you send a key that cannot be read on the way?

In 1984 Bennett and Brassard described how two people can obtain a common secret by sending single photons. The method needs no entanglement and no quantum computer, only a source, a fibre and detectors. It is the oldest protocol for [[quantum-key-distribution|quantum key distribution]] and still the one most often used.

## Four states

A bit can be written on a photon in two ways, for example in two kinds of polarization:

- in the basis \(Z\), with \(\ket0\) for 0 and \(\ket1\) for 1,
- in the basis \(X\), with \(\ket+\) for 0 and \(\ket-\) for 1.

Whoever measures in the basis that was used reads the bit without error. Whoever measures in the other gets a fair coin, and the original is gone. The two bases are as different as possible, and nothing about the photon tells which one was used.

For each photon Alice chooses a bit and a basis at random. Bob chooses a basis at random and measures. When this is done, they announce their bases over a public line and keep the rounds in which the bases agree.

## A worked example

Eight rounds might look like this.

- Round 1: Alice sends 1 in \(Z\), Bob measures \(Z\) and gets 1. Kept.
- Round 2: 0 in \(X\), measured in \(Z\), result 1. Dropped.
- Round 3: 0 in \(X\), measured in \(X\), result 0. Kept.
- Round 4: 1 in \(X\), measured in \(X\), result 1. Kept.
- Round 5: 1 in \(Z\), measured in \(X\), result 0. Dropped.
- Round 6: 0 in \(Z\), measured in \(Z\), result 0. Kept.
- Round 7: 1 in \(X\), measured in \(Z\), result 1. Dropped, though it happens to agree.
- Round 8: 0 in \(Z\), measured in \(X\), result 0. Dropped.

The kept bits are 1, 0, 1, 0. About half of the rounds survive. The bases are made public, but only after Bob has received the photons, when it is too late for a listener to use them.

## What a listener can do

Eve does not know the basis when the photon passes. Suppose that she measures each one halfway between the two bases, along the axis at \(22.5^\circ\) in polarization. Whichever of the four states was sent, she guesses the bit correctly with probability

\[
\cos^2 22.5^\circ \approx 0.854 .
\]

She sends on what she found. Bob's result is right if both steps, hers and his, went the right way or both went wrong:

\[
0.854^2 + 0.146^2 = 0.75 .
\]

So Bob has 25 % errors, just as many as if she had guessed a basis each time. To learn a lot, she must cause many errors. By comparing some of the bits, Alice and Bob notice.

Real lines have errors without any listener, usually a few percent. Alice and Bob cannot tell the two apart, so they blame every error on Eve and calculate how much she could know at most. Then they correct the errors, by [[information-reconciliation|information reconciliation]], and shorten the key until her knowledge is worthless, by [[privacy-amplification|privacy amplification]]. Shor and Preskill gave a short proof in 2000 that this works up to an error rate of 11 %. With messages in both directions, up to 20 % can be tolerated.

## Why the proof uses entanglement

Alice could prepare her photons in another way. She makes pairs in the [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\), sends one half to Bob, and measures her own half in \(Z\) or \(X\). For everyone outside, this is the same as sending one of the four states at random.

In this version the errors in the two bases say how far the pairs are from perfect Bell pairs. If they are nearly perfect, nobody else can be correlated with them. The proof concerns pairs that were never made, and it holds for the simple protocol because nobody could tell the difference.

## When the source is not perfect

A good source of single photons is hard to build. Most systems use a laser weakened until a pulse contains 0.1 photons on average. The numbers then vary by chance: about 90 % of the pulses are empty, 9 % contain one photon, and about 0.5 % contain two or more.

Those with two are a danger. Eve can keep one photon, wait until the bases are announced, and measure it correctly without causing any error. Now consider 100 km of fibre, which lets 1 % of the light through. Bob expects a photon in about 0.1 % of the pulses. The pulses with two or more photons are five times as frequent. If Eve has a better line, she can block all single photons and send Bob only photons from the double pulses. He notices nothing, and she knows everything.

This is the [[photon-number-splitting-attack|photon-number-splitting attack]]. The remedy is simple. Alice varies the brightness of the pulses at random. Eve cannot tell the brightness of a single pulse, and blocking would affect bright and dim pulses differently. These [[decoy-state-protocols|decoy states]] are now a standard part of the protocol.

## Where it leads

Other attacks go for the detectors. [[measurement-device-independent-qkd|Measurement-device-independent protocols]] place these in the hands of an untrusted third party. The [[six-state-protocol|six-state protocol]] adds a third basis, the [[b92-protocol|B92 protocol]] makes do with two states, and the [[e91-protocol|E91 protocol]] uses entangled pairs openly.

The chapter [BB84: Preparing and Measuring](/education/cryptography/02-bb84.html) of Quantum Cryptography goes through the steps with exercises.
