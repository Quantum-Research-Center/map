## Why is multiplying easy and factoring hard?

Two large prime numbers can be multiplied in an instant. Going back, from the product to the primes, defeats every known method for ordinary computers once the numbers are large enough. Much of the security of the internet has been built on this difference. In 1994 Shor showed that a quantum computer would remove it. The surprise is how: the quantum part does not look for factors at all. It looks for a rhythm.

## From factors to a period

Let \(N\) be the number to factor. Choose a number \(a\) that has no factor in common with \(N\), and write down the remainders of its powers after division by \(N\):

\[
a^0,\ a^1,\ a^2,\ a^3,\ \dots \pmod N .
\]

There are only finitely many remainders, so the list repeats. The smallest \(r > 0\) with \(a^r = 1 \pmod N\) is the period, also called the order of \(a\).

Suppose that \(r\) is even. Then \(a^r - 1\) can be split:

\[
\big(a^{r/2} - 1\big)\big(a^{r/2} + 1\big) = 0 \pmod N .
\]

The product is a multiple of \(N\). The first bracket is not one, since \(r\) is the smallest period. If the second is not one either, then \(N\) divides the product without dividing either bracket, so each of them must contain some of its prime factors. The greatest common divisor of \(a^{r/2} - 1\) and \(N\), which Euclid's method finds quickly, is a factor.

For an odd \(N\) with at least two different prime factors, a random \(a\) works with probability of at least one half. If it fails, choose another. All of this was known before quantum computers. The hard step is \(r\), which can be about as large as \(N\) itself, so listing the powers would take forever.

## Finding the period

Multiplication by \(a\) modulo \(N\) only rearranges the remainders, so it is a unitary:

\[
U\ket y = \ket{ay \bmod N} .
\]

Applying it \(r\) times to \(\ket1\) leads back to \(\ket1\). Therefore its eigenvalues on these states are \(e^{2\pi i s/r}\) with \(s = 0, 1, \dots, r - 1\). The period is written in the phases.

[[phase-estimation|Phase estimation]] reads them. It needs the powers \(U^{2^j}\), and here lies the key to the speed. \(U^{2^j}\) is multiplication by \(a^{2^j} \bmod N\), a number found by squaring \(j\) times. A huge power costs no more than a single multiplication.

It also needs an eigenstate, and none is known. But \(\ket1\) is the sum of all \(r\) of them with equal weights. Starting from \(\ket1\), one obtains \(s/r\) for a random \(s\), and any \(s\) without a common factor with \(r\) will do.

## A worked example

Factor \(N = 21\) with \(a = 2\). The powers are

\[
1,\ 2,\ 4,\ 8,\ 16,\ 11,\ 1,\ \dots
\]

so \(r = 6\). A quantum computer does not see this list. Use a register of 9 qubits, with \(Q = 512\) values, a little more than \(N^2 = 441\). The measured number is likely to be close to a multiple of \(512/6 \approx 85.3\).

Say that the result is 427. Then \(427/512 \approx 0.83398\) should be near \(s/r\) with a denominator below 21. The method of continued fractions finds the only candidate, \(5/6 \approx 0.83333\). So \(r = 6\).

Check: \(2^6 = 64 = 3 \cdot 21 + 1\). Now \(2^{3} = 8\), and the two brackets are \(7\) and \(9\). The greatest common divisor of 7 and 21 is 7, that of 9 and 21 is 3. Indeed \(21 = 3 \times 7\).

A different result, 171, would give \(171/512 \approx 1/3\) and the guess \(r = 3\). But \(2^3 = 8 \ne 1\). The fraction \(2/6\) was shortened to \(1/3\). Testing small multiples of the guess, or running again, repairs this. Every answer can be checked at once, so an algorithm that sometimes fails is no worse than one that needs a few more tries.

## What it costs

For a number of \(n\) bits, nearly all the work is in the multiplications, about \(n^3\) elementary gates with simple methods. The Fourier transform at the end costs almost nothing in comparison. The best classical method known, the number field sieve, takes a time that grows faster than any power of \(n\).

Demonstrations have so far factored only very small numbers, often with circuits simplified by knowing the answer. Numbers used in practice have 2048 bits. This takes billions of gates, so [[quantum-error-correction|error correction]] is needed, and with it many more qubits than the few thousand in the algorithm. An estimate of 2019, published in 2021, was 20 million noisy qubits for eight hours. Gidney reduced this in 2025 to less than a million for less than a week. The machines of today are far from it, but the target has been moving towards them.

## What it breaks

The same idea finds discrete logarithms. So it breaks RSA, the Diffie–Hellman key exchange and the cryptography based on elliptic curves. It does not break everything. Ciphers such as AES have no period to find, and longer keys are enough to protect them. Replacements for the methods that fall, called [[post-quantum-cryptography|post-quantum cryptography]], rest on problems without a known rhythm and are being installed now, because messages recorded today could be read later.

It has not been proved that factoring is hard for classical computers. The advantage is over the best method known.

## Where it leads

Shor's algorithm is one case of the [[hidden-subgroup-problem|hidden subgroup problem]], which asks for hidden symmetries of all kinds. [[regev-factoring|Regev's algorithm]] of 2023 uses smaller circuits, run several times. The circuits for multiplication are studied in [[quantum-arithmetic|quantum arithmetic]], where most of the savings have been found.

The chapter [Order Finding & Factoring](/education/programming/11-order-finding.html) of Quantum Programming builds the quantum part in code.
