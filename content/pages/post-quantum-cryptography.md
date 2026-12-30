## What replaces the codes that a quantum computer breaks?

Much of the security of the internet rests on two problems, factoring and discrete logarithms. [[shors-algorithm|Shor's algorithm]] solves both. No machine today is large enough to run it on real keys, and nobody knows when one will be. There are still two reasons to act now. Encrypted messages can be recorded today and read later, once the machine exists. And replacing the cryptography in every phone, bank and power station takes many years.

Post-quantum cryptography is the replacement. In spite of its name it uses no quantum physics. It runs on ordinary computers and ordinary lines. Only the mathematical problems are different, chosen so that quantum computers do not seem to help.

## Why some problems resist

Shor's algorithm works because factoring hides a rhythm, and a quantum computer is good at finding rhythms. A problem without such a structure gives it nothing to hold on to. What remains is [[grovers-algorithm|Grover's search]], which speeds up plain trial and error, but only from \(N\) steps to about \(\sqrt N\). Doubling the length of a key makes up for that.

Several families of problems have been studied for this purpose:

- **Lattices.** Find a short vector in a regular grid of points in hundreds of dimensions.
- **Codes.** Correct the errors in a message that was encoded with a code that looks random. This goes back to McEliece in 1978.
- **Hash functions.** Find an input that gives a prescribed output. This is enough for [[hash-based-signatures|signatures]], and little else has to be assumed.

## Learning with errors

The most important schemes use a problem introduced by Regev in 2005. Take a secret list of numbers \(\mathbf s\), and give away many equations about it. If they are exact, school algebra finds \(\mathbf s\) at once. Now add a small random error to every equation. The same algebra adds and multiplies the errors until nothing is left but noise. No fast method is known, classical or quantum.

## A worked example

Calculate with remainders modulo 17. The secret is \(\mathbf s = (3, 5)\). The public key is a list of equations with small errors:

- \(2s_1 + 7s_2 \approx 8\): exactly it would be \(41 \to 7\), the error is \(+1\).
- \(11s_1 + 4s_2 \approx 1\): exactly \(53 \to 2\), the error is \(-1\).
- \(6s_1 + 13s_2 \approx 15\): exactly \(83 \to 15\), the error is 0.

**Encrypt.** To send one bit, add up a random selection of the equations, for instance the first two:

\[
13s_1 + 11s_2 \approx 9 .
\]

For the bit 0 send this as it is. For the bit 1 add 8, about half of 17, to the right side, which gives \(17 \to 0\). Send the numbers \((13, 11)\) and 0.

**Decrypt.** Whoever knows \(\mathbf s\) calculates \(13\cdot3 + 11\cdot5 = 94 \to 9\) and subtracts it from the number received: \(0 - 9 = -9 \to 8\). The result is near 8 and not near 0, so the bit is 1. The small errors do not matter, as long as their sum stays below a quarter of 17.

**Attack.** Whoever does not know \(\mathbf s\) must find out which equations were added, or solve the equations with their errors. With two unknown numbers one can try all 289 possibilities. Real schemes use hundreds of unknowns.

## The standards

After a public competition of eight years, in which candidates were attacked by everybody who cared to, the American institute NIST published the first standards in 2024.

- [[ml-kem|ML-KEM]] agrees on a key. It rests on a version of learning with errors with extra structure, which makes the keys shorter.
- [[ml-dsa|ML-DSA]] signs, on a similar basis.
- SLH-DSA signs using only a hash function. It is slower and its signatures are longer, but it depends on the least.

They cost space more than time. A public key of the middle version of ML-KEM has 1,184 bytes, and the usual method with elliptic curves needs 32. A signature of ML-DSA at the same level has 3,309 bytes in place of 64. For a web page this hardly matters. For a small chip on a slow radio link it can.

## How sure can one be?

Nobody has proved that these problems are hard, just as nobody has proved it for factoring. Confidence comes from attempts that failed. Some attempts succeed. SIKE, based on [[isogeny-based-cryptography|maps between elliptic curves]], had survived years of study and reached a late round of the competition. In 2022 it was broken on an ordinary computer within hours.

For this reason many systems use both methods at once, an old one and a new one. A listener then has to break both.

## Compared with quantum key distribution

[[quantum-key-distribution|Quantum key distribution]] does not depend on any problem being hard. But it needs special equipment, reaches limited distances, and still requires a way to make sure who is at the other end. Post-quantum methods work on any network and also provide signatures. For most uses they are the answer. The two do not exclude each other, and where a secret must last for decades, both may be used together.

## Where it leads

The hard problems about lattices are described under [[regev-lwe|learning with errors]]. How large a quantum computer would have to be to break the old methods is a matter of [[resource-estimation|resource estimation]], and those estimates have been falling.
