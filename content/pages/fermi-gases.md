## What do particles do that cannot share a state?

Cool a gas of ordinary atoms, and they slow down until they hardly move. Cool a gas of [[fermions|fermions]], and most of them keep moving. The [[pauli-exclusion-principle|exclusion principle]] lets only one of them into each state. When the slow states are taken, the rest must be fast, however cold it is. The electrons in a piece of copper form such a gas. At room temperature they already behave almost as if they were at absolute zero.

## Filling the states

Neglect all forces between the particles, and put \(N\) of them in a box of volume \(V\). Each momentum \(\hbar\mathbf k\) that fits into the box is one state, or two with the two directions of [[spin|spin]]. At zero temperature the states are filled in the order of their energy \(\hbar^2k^2/2m\). In the space of all \(\mathbf k\) the filled states form a ball, the Fermi sea, and its surface is where the filling stops.

The allowed values of \(\mathbf k\) have the density \(V/(2\pi)^3\). A ball of radius \(k_F\) with two spins contains

\[
N = 2\cdot\frac{V}{(2\pi)^3}\cdot\frac{4\pi}{3}k_F^3 ,
\]

and with the density \(n = N/V\) this gives

\[
k_F = (3\pi^2 n)^{1/3}, \qquad E_F = \frac{\hbar^2 k_F^2}{2m} .
\]

\(E_F\) is the Fermi energy. It depends only on how closely the particles are packed and on their mass. The average energy is \(\tfrac35E_F\), so a Fermi gas has energy, and pushes against its walls, even at absolute zero.

## A worked example

Copper has one mobile electron for each atom, \(n = 8.5 \times 10^{28}\) in a cubic metre. The formulas give

- \(k_F = 1.36 \times 10^{10}\) per metre,
- \(E_F = 7.0\) eV,
- a speed at the surface of \(1.6 \times 10^6\) m/s, half a percent of the speed of light,
- a pressure \(\tfrac25nE_F \approx 38\) GPa, almost 400,000 times that of the air.

Expressed as a temperature, \(E_F/k_B\) is about 82,000 K. Compared with this, 300 K is almost nothing.

For a gas of lithium atoms in a laboratory, at \(10^{18}\) atoms in a cubic metre, the same formula gives 0.4 millionths of a kelvin. The atoms are ten thousand times heavier and much farther apart. The physics is the same, on a scale smaller by a factor of 200 billion.

## Only the surface takes part

At a temperature \(T\) a particle can gain an energy of about \(k_BT\). Deep in the sea this is impossible, since all states within reach are full. Only particles within about \(k_BT\) of the surface can respond. Their share is about

\[
\frac{T}{T_F} \approx \frac{300}{82{,}000} \approx 0.4\,\% .
\]

This solved an old puzzle. If the electrons in a metal carry current like a free gas, they should also absorb heat like one, and measurements showed that they hardly do. Sommerfeld explained it in 1928: nearly all electrons are locked in place by the others. Their contribution to the heat capacity is proportional to \(T\), and one can see it only at low temperature, when the vibrations of the crystal have died down.

The same holds for the current. A voltage shifts the whole sea a little, and what counts is what happens at the surface. This is why the properties of a metal depend on the shape of its [[fermi-surface|Fermi surface]].

## Why may the forces be neglected?

Electrons repel each other strongly, so the model should fail. It works because the exclusion principle also limits collisions. Two electrons near the surface can only scatter into empty states, and there are few within reach. An electron slightly above the surface lives long, and longer the closer it is. It drags a cloud of disturbance along, which changes its mass, and otherwise behaves like a free particle. This is Landau's [[fermi-liquid-theory|Fermi liquid theory]].

There is one important exception. If the particles attract each other, however weakly, the filled sea is unstable at low temperature, and pairs form. It is the step towards superconductivity, on the page on [[cooper-pairs|Cooper pairs]].

## From stars to traps

A white dwarf is held up by the pressure of its electrons, a neutron star largely by that of its neutrons. In heavy stars the particles become nearly as fast as light, the pressure rises less when the star is squeezed, and beyond a certain mass nothing prevents the collapse.

Since 1999 Fermi gases can also be made from atoms held by light and magnetic fields. Their great advantage is that the force between the atoms can be adjusted with a magnetic field, through a [[feshbach-resonances|Feshbach resonance]]. As the attraction is increased, large loose pairs change smoothly into small, tightly bound molecules, and the gas remains superfluid all the way. This is the [[bcs-bec-crossover|BCS–BEC crossover]].

## Where it leads

Adding the crystal to the free gas gives [[band-theory|band theory]], and with it the difference between metals and insulators. The excitations near the surface, electrons above and holes below, are the first example of [[quasiparticles|quasiparticles]]. What bosons do in place of filling up a sea is [[boseeinstein-condensation|Bose–Einstein condensation]].
