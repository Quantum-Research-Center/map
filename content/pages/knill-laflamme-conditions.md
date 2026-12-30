## Which errors can be undone?

A quantum code hides a state in a larger system, so that damage can be found and repaired. Whether this works depends on the code and on the damage. The three-qubit code \(\alpha\ket{000} + \beta\ket{111}\) recovers from a flip of any one qubit and is helpless against a change of sign. It would be good to know this without having to search for a repair. In 1997 Knill and Laflamme gave a test that needs only the code and the list of errors.

## The conditions

Let \(\ket{i}\) be a basis of the code, which spans the states that may be stored, and let \(E_a\) be the possible errors, for instance the [[kraus-operators|Kraus operators]] of the noise. The errors can be corrected exactly when

\[
\bra i E_a^\dagger E_b \ket j = c_{ab}\,\delta_{ij}
\]

for all of them, with numbers \(c_{ab}\) that do not depend on \(i\) and \(j\). With the projector \(P\) onto the code this reads \(P E_a^\dagger E_b P = c_{ab} P\).

The formula contains two demands.

- **Different code states stay apart.** For \(i \ne j\) the right side is zero. After any errors, \(\ket i\) and \(\ket j\) must still be orthogonal. If they were not, no later step could separate them.
- **All code states suffer equally.** For \(i = j\) the value is the same for every \(i\). If one state were damaged more than another, the damage itself would say something about what is stored.

## Why they are needed

The second demand is the deeper one. The number \(c_{ab}\) is what the environment keeps: up to a transpose, the matrix \(c\) is its state after the noise. If \(c\) depended on the stored state, the environment would have learned something about it. Learning about a superposition disturbs it, and no operation on the code alone can take the knowledge back. So a state can be recovered exactly when nothing about it has leaked out.

## Why they are enough

The matrix \(c\) is Hermitian and can be diagonalised. This replaces the errors by combinations \(F_k\) of them with

\[
P F_k^\dagger F_l P = d_k\,\delta_{kl}\,P .
\]

Each \(F_k\) carries the code, undistorted apart from a factor, into a space of its own, and these spaces are orthogonal. So one can measure in which space the system is, which reveals \(k\) and nothing about the state, and then turn that space back into the code by a unitary.

## Continuous errors

A qubit can be rotated by any small angle, and there are infinitely many angles. It seems that infinitely many conditions are needed. But the conditions are linear in the errors. If they hold for \(E_1, \dots, E_m\), they hold for every combination of these. Any operator on one qubit is a combination of \(I, X, Y\) and \(Z\). A code that corrects the three [[pauli-gates|Pauli errors]] on a qubit therefore corrects everything that can happen to it. The measurement of the error makes the choice: a small rotation becomes either no error at all or a full flip.

## A worked example

The test works for any system. Take light in a cavity, where the usual error is the loss of one photon, described by the [[creation-and-annihilation-operators|lowering operator]] \(a\) with \(a\ket n = \sqrt n\,\ket{n-1}\). Use the code (Michael and co-workers, 2016)

\[
\ket{0_L} = \frac{\ket0 + \ket4}{\sqrt2}, \qquad \ket{1_L} = \ket2 ,
\]

where the numbers count photons. The errors are \(I\) and \(a\).

- **No loss in either.** The two states are orthogonal and have length one.
- **No loss against one loss.** The code uses only even numbers. After one loss the number is odd, so \(\bra i a \ket j = 0\) for all \(i\) and \(j\).
- **One loss in both.** Here \(\bra i a^\dagger a\ket i\) is the mean number of photons. For \(\ket{0_L}\) it is \((0 + 4)/2 = 2\), and for \(\ket{1_L}\) it is 2 as well. The states after the loss are \(\sqrt2\,\ket3\) and \(\sqrt2\,\ket1\), which are orthogonal.

All conditions hold, with \(c_{II} = 1\), \(c_{aa} = 2\) and the others zero. To correct, measure whether the number of photons is even or odd. If it is odd, a photon was lost, and one maps \(\ket3 \to \ket{0_L}\) and \(\ket1 \to \ket{1_L}\).

Now try the simpler code \(\ket{0_L} = \ket0\), \(\ket{1_L} = \ket2\). The even-odd test still detects a loss. But the mean numbers are 0 and 2. A lost photon proves that the state was \(\ket{1_L}\), so the environment has made a measurement and the superposition is gone. Equal photon numbers are not a decoration. They are the condition.

A real cavity adds one complication: even when no photon is lost, the parts with more photons slowly fade, as every moment without a loss makes fewer photons more likely. The code corrects this too, but only to first order in the loss.

## More than one error for the same damage

The numbers \(c_{ab}\) with \(a \ne b\) need not vanish. Different errors may have the same effect on the code and then need the same repair, so there is no reason to tell them apart. Such codes are called [[degenerate-codes|degenerate]], and they have no counterpart among classical codes.

## Where it leads

For errors that are products of Pauli operators, the conditions turn into simple counting, which is the theory of [[stabilizer-codes|stabilizer codes]]. The smallest undetected error gives the [[code-distance|distance]] of a code. When the conditions hold only nearly, recovery is nearly possible, the subject of [[approximate-quantum-error-correction|approximate error correction]].

The chapter [Correctable Errors](/education/error-correction/02-correctable-errors.html) of Quantum Error Correction proves the theorem.
