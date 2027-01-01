## Why do molecules have a shape?

Water is bent, with an angle of about \(104.5^\circ\). Chemists draw it that way and build models from balls and sticks. But the [[schrodinger-equation|Schrödinger equation]] of the water molecule contains only three nuclei and ten electrons, all of them spread-out waves. Nothing in it looks like a shape.

The shape comes from a difference in weight. Even the lightest nucleus is 1836 times heavier than an electron. Forces of the same size move it much more slowly, and the two motions can be treated one after the other. Max Born and Robert Oppenheimer showed how in 1927.

## Electrons first

Imagine flies around a slowly walking cow. At each moment the swarm has the form that suits the present position of the cow. The flies never notice that it moves.

In the same way, hold the nuclei fixed at the positions \(R\) and solve for the electrons alone:

\[
H_{\rm el}(R)\,\ket{\phi(R)} = E(R)\,\ket{\phi(R)} .
\]

Do this for many positions. The energy \(E(R)\), which includes the repulsion between the nuclei, forms a landscape called the potential energy surface. In the second step the nuclei move in this landscape as if the electrons were not there. Its valleys are the stable molecules, and the position of the lowest point is what we call the shape. The passes between valleys are the ways by which chemical reactions go.

Why may the electrons be left in their lowest state? This is the [[adiabatic-theorem|adiabatic theorem]]: a slow change does not excite a system with a gap.

## Three ladders of energy

The difference in weight sorts the energies of a molecule. With the electron mass \(m\) and the nuclear mass \(M\), they stand roughly in the ratios

\[
1 \;:\; \sqrt{\frac mM} \;:\; \frac mM .
\]

The first is for electrons, the second for vibrations and the third for rotations. That is why molecules have three kinds of spectrum: visible or ultraviolet light excites the electrons, infrared the [[molecular-vibrations|vibrations]], and microwaves or far infrared the rotation.

## A worked example

In the hydrogen molecule \(\mathrm{H_2}\) two protons swing against each other, so the mass that counts is half a proton mass, 918 electron masses. The formula predicts steps of about \(\sqrt{918} \approx 30\). Measured are:

- Electrons: about 11 eV.
- Vibration: 0.516 eV, smaller by a factor of 22.
- Rotation: 0.0147 eV, smaller again by a factor of 35.

Now replace the protons by deuterons, which are twice as heavy. The electrons do not care about the weight of the nuclei, so the landscape \(E(R)\) stays the same. Only the motion in it becomes slower. For a vibration the frequency should fall by \(\sqrt2\):

\[
\frac{0.516\ \text{eV}}{\sqrt2} = 0.365\ \text{eV} .
\]

The measured value is 0.371 eV. The small difference arises because the valley is not exactly a parabola.

The approximation also predicts that \(\mathrm{D_2}\) is harder to break. Even at rest a molecule keeps half a step of vibration, 0.270 eV for \(\mathrm{H_2}\) and 0.192 eV for \(\mathrm{D_2}\). Both start from the same valley, so \(\mathrm{D_2}\) lies lower by 0.078 eV. That is the difference measured between the energies needed to break them, 4.478 and 4.556 eV. Reactions in which a hydrogen atom is moved can run several times more slowly with deuterium, and chemists use this to find out which step of a reaction is the slow one.

## Where it fails

The approximation needs a gap between the electronic levels. In some arrangements of the nuclei two landscapes touch. Near such a [[conical-intersections|conical intersection]] the electrons can no longer follow, and the molecule passes from one surface to the other within femtoseconds.

This is not a rare defect. It is how many molecules get rid of the energy of light. When light falls on the retina, the molecule retinal turns about one of its bonds within about 200 femtoseconds by passing such a point, and this is the first step of seeing. DNA protects itself from ultraviolet light in a similar way.

In metals there is no gap at all. Vibrations and electrons exchange energy, which causes electrical resistance. At low temperature the same exchange binds electrons into [[cooper-pairs|Cooper pairs]].

## What it means for computing

Almost all of quantum chemistry rests on this division. A program does not solve "the molecule". It finds the energy of the electrons for one arrangement of the nuclei, then for the next. This is the problem of [[electronic-structure|electronic structure]], and it is also what is meant when [[quantum-algorithms-for-chemistry|quantum computers]] are proposed for chemistry. The rate of a reaction depends on the height of a pass, and an error of 0.06 eV changes the rate at room temperature by a factor of ten. The energies must therefore be very exact.

## Where it leads

The simplest answer for the electrons builds [[molecular-orbitals|molecular orbitals]] from those of the atoms. More precise answers come from methods such as [[density-functional-theory|density functional theory]]. If the nuclei are led around a conical intersection, the electrons return with the opposite sign, an early example of the [[berry-phase|Berry phase]].

The chapter [Dynamics](/education/qubit-mechanics/07-dynamics.html) of Qubit Mechanics explains how a state follows its Hamiltonian in time.
