## How few states are enough to send a secret?

The [[bb84-protocol|BB84 protocol]] uses four states in two bases. Is that necessary? The reason why a listener is noticed is that some of the states are not orthogonal, so that nobody can tell them apart reliably. Two states can already have this property. In 1992 Bennett showed that two are enough.

## The protocol

Alice sends \(\ket0\) for the bit 0 and \(\ket+ = (\ket0 + \ket1)/\sqrt2\) for the bit 1. Bob has the same problem as a listener: he cannot tell the states apart with certainty. But he can sometimes rule one out.

- He measures in the basis \(\ket0, \ket1\). If the result is 1, the state was not \(\ket0\). So the bit is 1.
- Or he measures in the basis \(\ket+, \ket-\). If the result is \(-\), the state was not \(\ket+\). So the bit is 0.
- In all other cases he has learned nothing certain.

He chooses between the two at random and tells Alice in which rounds he succeeded, though not which bit he found. They keep these rounds.

Bob's success is a matter of luck, and that is the point. Alice announces nothing about bases. A listener who measures in the same way also succeeds only now and then, and not in the same rounds as Bob.

## A worked example

How often does Bob succeed? Say the bit is 0, so the state is \(\ket0\). With probability \(\tfrac12\) he measures in \(\ket\pm\), and then he gets \(-\) with probability \(\tfrac12\). Together this is \(\tfrac14\), and for the bit 1 it is the same. Three quarters of the rounds are lost.

He can do better with a measurement that treats both states alike. For two states with overlap \(s\), the best that is possible without ever being wrong is

\[
1 - s = 1 - \tfrac{1}{\sqrt2} \approx 0.29 .
\]

This is [[unambiguous-state-discrimination|unambiguous state discrimination]]. The gain is small, and the simple version is easier to build.

If the states are closer together, Bob succeeds more rarely, and a listener has a harder time too. If they are orthogonal, both succeed always and there is no secret. The best choice lies between.

## The weak point

A listener can use the same trick. Eve intercepts each photon and makes the best measurement of this kind. In 29 % of the cases she knows the bit for certain. Then she sends Bob a fresh photon in the right state. In the other 71 % she sends nothing.

Bob sees no errors at all. What he sees is that many photons are missing. In a fibre many photons are missing anyway. If the line lets through less than 29 %, Eve can replace it by a perfect one, and her blocking looks exactly like the usual loss. Bob's kept bits are then all known to her.

In numbers: a good fibre loses 0.2 dB per kilometre, and 29 % corresponds to 5.3 dB. So beyond

\[
\frac{5.3}{0.2} \approx 27\ \mathrm{km}
\]

the simple protocol gives no protection whatever, even with perfect devices.

In BB84 this attack does not work. Its four states cannot be told apart without error even some of the time, because in the space of one qubit they are not linearly independent: any one of them can be written as a combination of two others. So nothing can be ruled in with certainty before the bases are known. Two different states of a qubit are always independent. Economy has its price.

## A repair

Bennett proposed a remedy in the same paper. The signal should be a weak pulse sent together with a strong one, and the bit is written on the phase between them. The strong pulse always arrives, since it contains many photons. If Eve blocks the weak pulse, the strong one arrives alone and produces results that would otherwise not occur. If she blocks both, the missing strong pulse gives her away. She can no longer hide behind the loss.

Security proofs followed later, and variants with a reference pulse are related to protocols in use today. The plain form with single photons is used mainly for teaching, since it shows the principle with the smallest number of parts.

## What it teaches

Three things about quantum secrecy become clear from this example.

- **What matters is that the states overlap,** not that there are two bases or any particular symmetry.
- **Counting errors is not enough.** A listener who causes no errors may still be there. One has to look at the losses as well.
- **More states can be safer.** The two extra states of BB84 serve mainly as a test. The [[six-state-protocol|six-state protocol]] goes further in this direction and tolerates somewhat more noise.

## Where it leads

The idea of using weak light with a phase reference is common in practical systems, where [[decoy-state-protocols|decoy states]] deal with the loss in another way. How well two states can be told apart at all is the subject of [[unambiguous-state-discrimination|state discrimination]].

The chapter [Sources, Detectors, and Quantum Links](/education/cryptography/05-practical-devices.html) of Quantum Cryptography explains why losses matter so much in practice.
