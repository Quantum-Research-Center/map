## Why does copper conduct and diamond not?

A copper wire carries current ten billion billion times more easily than glass or diamond, and often much more than that. Yet all of them are dense crowds of nuclei and electrons. Diamond even has about eight times as many outer electrons in each cubic centimetre as copper.

No other property of ordinary matter varies so much. The explanation needs two ideas: that electrons are waves, and that no two of them share a state.

## From levels to bands

A single atom has sharp energy levels. Bring two equal atoms together, and an electron can move from one to the other. Each level splits into two, one lower and one higher. With \(N\) atoms it splits into \(N\). A crystal has about \(10^{23}\) atoms, and the levels lie so close together that they form a continuous stretch, a band. Between the bands there may be gaps, energies that no electron in the crystal can have.

The same result comes from the other side. A free electron in a crystal is a wave that meets rows of atoms. For most wavelengths it passes through, which is the content of [[bloch-theorem|Bloch's theorem]]. If half a wavelength fits the distance between the rows, the reflections add up and the wave cannot travel. At these wavelengths the gaps open.

The simplest formula is that of a chain in which electrons hop between neighbours, the [[tight-binding-model|tight-binding model]]:

\[
E(k) = E_0 - 2J\cos(ka) .
\]

Here \(a\) is the distance between atoms and \(J\) the strength of the hopping. The band is \(4J\) wide. The more the atoms overlap, the wider it is.

## Filling the bands

Now put the electrons in. By the [[pauli-exclusion-principle|Pauli exclusion principle]] each state takes two, one for each [[spin|spin]]. A band of a crystal with \(N\) cells holds \(2N\) electrons, and the bands fill from the bottom.

What matters is the last band. To carry a current, electrons must change to states with a little more energy that move in the wanted direction.

- **Partly full band.** Such states are free, right above the highest filled one. The crystal is a metal.
- **Full band, then a gap.** For every electron moving to the right another moves to the left, and none can change. The crystal is an insulator.
- **Full band and a small gap.** Heat lifts a few electrons across. The crystal is a semiconductor.

With one outer electron per cell, copper fills half a band. Diamond has eight in each cell of two atoms, which fill four bands completely. An even number does not guarantee an insulator, because bands can overlap in energy. This is why magnesium is a metal.

## A worked example

How many electrons does heat lift across a gap \(E_g\)? The number is governed by the factor

\[
e^{-E_g/2k_BT} .
\]

At 300 K, \(k_BT = 0.0259\) eV.

- Silicon, 1.12 eV: \(4 \times 10^{-10}\).
- Diamond, 5.47 eV: \(10^{-46}\).

Five times the gap makes a difference of 36 powers of ten. In practice a pure cubic centimetre of silicon has about \(10^{10}\) mobile electrons, and in diamond there are none.

This also shows why silicon is so useful. It has \(5 \times 10^{22}\) atoms in a cubic centimetre. Replace one in five million by phosphorus, which has one electron more. The extra electrons are held so weakly that they are free at room temperature. Now there are \(10^{16}\), a million times more than before. One impurity in five million atoms changes the conductivity a millionfold, and electronics is the art of placing such impurities.

The gap can also be seen. An electron that falls back across it gives off a photon with the energy of the gap:

- Gallium arsenide, 1.42 eV: 873 nm, infrared, as in remote controls.
- Gallium nitride, 3.4 eV: 365 nm, ultraviolet. Mixed with indium it gives blue, the basis of white LED lamps.

Diamond is clear because visible photons, up to about 3.1 eV, are too weak to lift an electron over its gap.

## Electrons with a different mass

Near the bottom of a band the energy grows with the square of \(k\), as for a free particle, but with a different mass. In gallium arsenide electrons move as if they had 7 % of their usual mass. At the top of a full band a missing electron behaves like a positive particle, a hole. In [[graphene|graphene]] the bands meet in a point and the energy grows in a straight line, so the electrons move as if they had no mass at all.

## Where it fails

Band theory treats each electron as moving on its own in an average potential. It is surprising how well this works, since electrons repel each other strongly. [[fermi-liquid-theory|Fermi liquid theory]] explains why it often does.

Sometimes it does not. Nickel oxide should be a metal by counting, but it is a very good insulator. Each electron stays at its own atom, since sharing one would cost too much energy. Such Mott insulators are described by the [[hubbard-model|Hubbard model]], and the copper oxides that become superconducting at high temperature are close relatives.

There is also something that the energies alone do not show. The waves of a band can be twisted as \(k\) runs through all its values. A crystal with a full, twisted band is insulating inside and conducts at its surface. These are the [[topological-insulators|topological insulators]].

## Where it leads

The boundary between filled and empty states in a metal is its [[fermi-surface|Fermi surface]], which decides most of its properties. Confining electrons in a tiny piece of semiconductor makes a [[quantum-dots|quantum dot]], which has sharp levels again, like an atom.

The chapter [Semiconductor Spins](/education/hardware/11-semiconductor-spins.html) of Quantum Hardware uses bands and gaps to hold single electrons as qubits.
