## Can two people agree on a secret while someone listens?

If Alice and Bob share a random string of bits that nobody else knows, they can send a message in perfect secrecy: add the string to the message bit by bit, and use it only once. The difficulty is the string itself, the key. It has to reach both of them, and anything sent by ordinary means can be copied on the way without leaving a trace.

Today's key exchange relies on problems believed to be hard, such as factoring. A listener may store everything now and solve the problem later. Quantum key distribution rests on something else. A quantum signal cannot be read without a chance of changing it, so listening leaves evidence.

## Why reading leaves a trace

Suppose a listener, Eve, wants to tell apart two states \(\ket\psi\) and \(\ket\phi\) that are not orthogonal, and return them unharmed. Her device starts in a state \(\ket e\) and interacts with the signal:

\[
\ket\psi\ket e \mapsto \ket\psi\ket{e_\psi}, \qquad \ket\phi\ket e \mapsto \ket\phi\ket{e_\phi} .
\]

The interaction is [[unitary-operators|unitary]], so it keeps inner products:

\[
\braket{\phi}{\psi} = \braket{\phi}{\psi}\,\braket{e_\phi}{e_\psi} .
\]

Since \(\braket{\phi}{\psi} \ne 0\), it can be cancelled, and \(\braket{e_\phi}{e_\psi} = 1\). The two states of her device are the same, and she has learned nothing. Any information about signals that are not orthogonal must be paid for with disturbance. The [[no-cloning-theorem|no-cloning theorem]] is a close relative: she cannot keep a copy either.

## A protocol

The first protocol, [[bb84-protocol|BB84]], is still the standard one.

- **Send.** For each round Alice picks a random bit and a random basis, either \(\ket0, \ket1\) or \(\ket\pm = (\ket0 \pm \ket1)/\sqrt2\), and sends the bit as a state of that basis.
- **Measure.** Bob measures each signal in one of the two bases, chosen at random.
- **Sift.** They announce the bases, not the bits, and keep the rounds where the bases agree. There, without disturbance, the bits agree too.
- **Test.** They reveal a random sample of the kept bits and count the errors.
- **Correct and shorten.** If there are few errors, they correct the rest over the public channel and then compress the string to a shorter one, about which Eve knows almost nothing. If there are too many, they stop.

The last step matters. The test does not show that nobody listened. It limits how much a listener can know, and the shortening, called privacy amplification, removes that much.

Another family of protocols uses entangled pairs instead, as in [[e91-protocol|E91]]. If both halves of a pair are perfectly correlated in two different bases, the pair is in a pure entangled state, and a pure state cannot be correlated with anything else. Security proofs often treat BB84 in this way too, as if Alice had sent halves of entangled pairs.

## A worked example

Eve intercepts every signal, measures it in one of the two bases at random, and sends on the state she found.

Look at the rounds that Alice and Bob keep. With probability \(\tfrac12\) Eve chose their basis, learns the bit and causes no error. With probability \(\tfrac12\) she chose the other one. What she sends on is then a state of the wrong basis, and Bob's result is a fair coin, wrong half the time. The error rate is

\[
\tfrac12 \cdot 0 + \tfrac12 \cdot \tfrac12 = \tfrac14 .
\]

If Alice and Bob compare \(n\) of the bits, the chance that no error shows is \((3/4)^n\). For \(n = 50\) it is about \(6 \times 10^{-7}\), and for \(n = 100\) about \(3 \times 10^{-13}\).

Eve can be more careful and cause fewer errors, learning less. Against the best attack, with one-way error correction, long strings give a secret key of

\[
r = 1 - 2h(e)
\]

bits for each kept bit, where \(e\) is the error rate in both bases and \(h(e) = -e\log_2 e - (1-e)\log_2(1-e)\). One \(h(e)\) pays for correcting the errors, the other for removing what Eve may know. With 3 % errors the rate is 0.61, with 5 % it is 0.43, and at 11.0 % it reaches zero. Better processing of the raw bits can tolerate somewhat more, but no processing can make a key from BB84 at the 25 % that the simple attack causes.

## What it needs and what it does not give

- **An authenticated channel.** Alice and Bob must know that they are talking to each other, or Eve can pretend to be Bob to Alice and Alice to Bob. A short key shared beforehand is enough, so strictly speaking the method makes a long key grow from a short one.
- **Devices that do what the proof assumes.** Real light sources sometimes send two photons instead of one, and detectors can be blinded by bright light. Such gaps have been used in [[quantum-hacking|successful attacks]] on real systems. [[decoy-state-protocols|Decoy states]] and [[measurement-device-independent-qkd|protocols that need not trust the detectors]] close some of them.
- **Photons that arrive.** Losses in fibre grow exponentially with distance, and a quantum signal cannot be amplified. Without [[quantum-repeaters|quantum repeaters]], the key rate has a [[plob-bound|limit set by the loss alone]].

It also protects only the key. An attacker who can block the line can prevent any key from being made. The alternative, new classical methods believed to resist quantum computers, is called [[post-quantum-cryptography|post-quantum cryptography]]. It needs no new hardware and rests on computational assumptions again. The two can be combined.

## Where it leads

Long links are built today by relaying keys through stations that must be trusted, and [[satellite-qkd|satellites]] reach distances that fibre cannot. The strongest form, [[device-independent-qkd|device-independent key distribution]], needs no trust in the inner workings of the devices, only the violation of a Bell inequality.

The [Quantum Cryptography](/education/cryptography/index.html) course follows a key from the first signal to a finished protocol.
