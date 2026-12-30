## Can a current flow through an insulator without a voltage?

Put a layer of insulating material, a few atoms thick, between two pieces of [[superconductivity|superconductor]]. Single electrons can cross it by [[quantum-tunneling|tunnelling]], but one would think that pairs of electrons hardly ever do. If one electron gets through with a small probability, two at once should have the square of it. In 1962 Josephson, then a student of 22, calculated that the pairs cross just as easily, and without any voltage. Within a year this was seen in experiments.

## Two waves that touch

In a superconductor all pairs share one wave, \(\psi = \sqrt n\,e^{i\theta}\). Let the two sides have the phases \(\theta_1\) and \(\theta_2\). Through the thin layer the two waves leak into each other a little, with a strength \(K\):

\[
\begin{aligned}
i\hbar\,\dot\psi_1 &= E_1\psi_1 + K\psi_2, \\
i\hbar\,\dot\psi_2 &= E_2\psi_2 + K\psi_1 .
\end{aligned}
\]

This is the equation of a system with two states. A voltage \(V\) between the sides makes the energies differ by \(2eV\), because a pair has the charge \(2e\). Inserting the waves and separating sizes from phases gives two simple laws for the difference \(\varphi\) of the phases:

\[
I = I_c\sin\varphi, \qquad \dot\varphi = \frac{2eV}{\hbar} .
\]

The pairs do not cross one by one by chance. The whole wave crosses, and what flows is proportional to \(K\) and not to its square.

## What the laws say

**Without a voltage** the phase difference stays constant, and so does the current. It can have any value up to \(I_c\). Beyond this a voltage appears.

**With a constant voltage** the phase difference grows steadily, and the current swings back and forth. A direct voltage produces an alternating current. Its frequency is

\[
f = \frac{2e}{h}V = 483.6\ \mathrm{MHz} \quad\text{for } 1\ \mu\mathrm V .
\]

The relation contains nothing but two constants of nature. It does not depend on the metal, the size or the temperature. Frequencies can be measured better than anything else, so voltages can be too. Since 2019, when the values of \(e\) and \(h\) were fixed by definition, this is how the volt is realised.

## Two junctions in a ring

Let the current split and pass through two equal junctions, one in each arm of a ring. If a magnetic flux \(\Phi\) goes through the ring, the phases in the two arms differ, and the currents interfere like light behind two slits. The largest current without a voltage is

\[
I_\mathrm{max} = 2I_c\left|\cos\frac{\pi\Phi}{\Phi_0}\right|, \qquad \Phi_0 = \frac{h}{2e} .
\]

It goes from its maximum to zero when the flux changes by half a quantum, \(10^{-15}\) weber. Such a ring, called a SQUID, measures magnetic fields with extreme sensitivity. It can record the fields produced by currents in the brain, a billion times weaker than that of the Earth.

## A worked example

A junction also behaves like a coil. If the current is changed, the phase changes, and then there is a voltage. For small currents the inductance is

\[
L_J = \frac{\Phi_0}{2\pi I_c} .
\]

With \(I_c = 30\) nA this is 11 nH, as much as a wire coil far larger than the junction, which measures a fraction of a micrometre.

Unlike a real coil, it is not linear. A coil and a capacitor form an oscillator whose energy levels are equally spaced. With a junction in place of the coil the spacing shrinks from level to level. That makes it possible to use just the two lowest as a [[qubits|qubit]].

Two energies describe such a circuit, both given here as frequencies. The junction has \(E_J/h = \Phi_0I_c/2\pi h \approx 14.9\) GHz. The capacitor has the charging energy \(E_C\), for which 0.25 GHz is typical. The lowest transition is at about

\[
f_{01} \approx \sqrt{8E_JE_C} - E_C \approx 5.2\ \mathrm{GHz} ,
\]

and the next one lies lower by about \(E_C\), at about 5.0 GHz. A microwave pulse of 5.2 GHz that is not too short drives the first transition and leaves the second alone. This is a transmon, the most common of the [[superconducting-qubits|superconducting qubits]].

## A large thing that behaves like a small one

The phase \(\varphi\) is a property of the whole circuit, in which billions of electrons take part. Is it a quantum variable itself, one that can tunnel and have discrete levels? In the 1980s Clarke, Devoret and Martinis showed that it is. They cooled a junction until its phase escaped from a dip in the energy by tunnelling and not by heat, and with microwaves they found the discrete levels in the dip. For this they received the Nobel prize in 2025. Every superconducting quantum computer relies on what they found.

## Where it leads

The first circuits used as qubits were the [[charge-qubits|charge qubit]] and the [[flux-qubits|flux qubit]]. A junction driven by a strong signal amplifies a weak one while adding almost no noise. The [[josephson-parametric-amplifiers|parametric amplifiers]] built on this principle read out most superconducting qubits.

The chapter [Superconducting Circuits](/education/hardware/08-superconducting-circuits.html) of Quantum Hardware develops the qubits from the circuit.
