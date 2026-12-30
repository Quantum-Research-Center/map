## Why do atoms not collapse into their lowest state?

Systems tend towards low energy. One would expect all electrons of an atom to gather in the lowest orbital, close to the nucleus. Then heavy atoms would be tiny, and all elements would behave much alike. Instead, atoms have shells, and the chemistry changes completely from neon to sodium, by one electron. In 1925 Pauli found the rule behind it: no two electrons in an atom agree in all their quantum numbers.

## Where the rule comes from

Pauli read it from spectra. It follows from a property of all [[fermions|fermions]]: the state changes its sign when two of them are exchanged. If two electrons are in the same state \(a\), exchanging them changes nothing, so

\[
\ket{a, a} = -\ket{a, a} .
\]

Only the zero vector equals its own negative. The situation does not occur.

The rule is not a force. No energy is spent on keeping the electrons apart, and nothing travels between them. States with two electrons alike in everything simply do not exist. "The same state" includes the [[spin|spin]], so an orbital has room for two electrons, one up and one down.

## Building the elements

Count the orbitals. In the [[hydrogen-atom|hydrogen]] pattern the shell \(n\) has the values \(l = 0, \dots, n-1\), each with \(2l + 1\) orbitals. The sum is \(n^2\), and with two spins there are

\[
2n^2 = 2,\ 8,\ 18,\ \dots
\]

places. Helium has two electrons and fills the first shell. Neon has ten and fills the second. Both hardly react. Lithium and sodium have one electron more than a full shell, held loosely, and give it away easily. In larger atoms the electrons shield one another from the nucleus, so that the shells are filled in a slightly different order. But the periods of the table of elements are a consequence of counting.

## A worked example

How much does the rule matter? Take lithium, with three electrons, and imagine that they were allowed to share the lowest orbital.

Give each electron the hydrogen ground state for an adjustable nuclear charge \(\zeta\). With \(Z = 3\), \(k\) electrons and the unit 13.6 eV, the energy is

\[
E = k\zeta^2 - 2kZ\zeta + \frac{k(k-1)}{2}\cdot\frac54\,\zeta .
\]

The terms are the motion, the attraction by the nucleus, and the repulsion of each pair. The lowest value is at \(\zeta = Z - \tfrac{5}{16}(k-1)\) and is \(E = -k\zeta^2\).

For \(k = 3\) this gives \(\zeta = 2.375\) and \(E = -16.9\) units, or \(-230\) eV. By the [[variational-principle|variational principle]] the true energy without the rule would be this or lower.

Measured lithium has \(-203.5\) eV. It lies higher, so the exclusion principle is at work: the third electron is not where it would have the lowest energy. The two inner electrons alone have \(-198.1\) eV. In real lithium the third is therefore held by 5.4 eV. Without the rule it would be held by at least 32 eV, more tightly than in any real neutral atom, and lithium would not be a metal.

## Solids and stars

In a crystal the states form [[band-theory|bands]]. If the electrons fill the bands exactly up to a gap, none of them can move into a slightly different state, and the material insulates. If a band is partly filled, it conducts. The difference between copper and diamond is a matter of counting places.

Squeezing matter forces fermions into states of higher momentum, because the lower ones are taken. This resistance, the degeneracy pressure, does not need heat. It supports white dwarfs, in which electrons provide it. If the star is heavier than about 1.4 times the Sun, this is no longer enough.

That ordinary matter does not collapse is less obvious than it sounds. Electric forces alone would allow it. Dyson and Lenard proved in 1967 that matter is stable because electrons are fermions: twice as much of it has twice the energy and takes up twice the space. Lieb and Thirring gave a much shorter proof in 1975. For bosons this would be false.

## Has it been tested?

If the rule failed now and then, an electron in copper would sometimes drop into the full lowest shell of an atom and send out an X-ray with a slightly shifted energy. Experiments have looked for such X-rays with fresh electrons from a strong current, and have found none. The theory leaves no room for small violations either: the sign is either plus or minus.

## Where it leads

Many electrons that fill their states one by one form a [[fermi-gases|Fermi gas]]. The rule combined with the electric repulsion makes the spins of neighbouring electrons prefer a certain arrangement, the [[exchange-interaction|exchange interaction]], from which magnetism arises. It is also why the [[electronic-structure|electronic structure]] of molecules is hard to compute.

The chapter [Indistinguishable Systems](/education/foundations/14-identical-particles.html) of Quantum Foundations explains where the sign comes from.
