## How do all the electrons agree?

Cooper showed in 1956 that two electrons above a filled Fermi sea bind into a [[cooper-pairs|pair]], however weak their attraction. But in a metal there is no reason why only two should do so. If one pair gains energy, so do all, and then the sea on which the argument rested is no longer there. The state has to be found for all electrons together. Bardeen, Cooper and Schrieffer succeeded in 1957, and their theory explained nearly everything known about superconductors at the time.

## The state

The electrons are paired in advance: a state with momentum \(\mathbf k\) and spin up goes with the state \(-\mathbf k\) and spin down. Each such pair of places is either empty or full. The idea, which came to Schrieffer on the New York subway, was to put each into a superposition of the two:

\[
\ket{\mathrm{BCS}} = \prod_{\mathbf k}\big(u_{\mathbf k} + v_{\mathbf k}\,c^\dagger_{\mathbf k\uparrow}c^\dagger_{-\mathbf k\downarrow}\big)\ket{\mathrm{empty}} .
\]

Here \(|v_{\mathbf k}|^2\) is the probability that the pair of places is full, and \(|u_{\mathbf k}|^2 + |v_{\mathbf k}|^2 = 1\).

A curious feature is that the number of electrons is not fixed. The state is a superposition of different numbers. In return all pairs share a definite phase, and this phase is what the [[josephson-effect|Josephson effect]] makes visible. Number and phase are related like position and momentum. In a piece of metal with \(10^{20}\) electrons, an uncertainty of \(10^{10}\) in the number is of no importance.

## The gap

Choosing the \(u\) and \(v\) that give the lowest energy leads to a new energy for adding a single electron. Let \(\xi\) be its energy above the Fermi energy in the ordinary metal. In the superconductor it is

\[
E = \sqrt{\xi^2 + \Delta^2} .
\]

It is never less than \(\Delta\), the gap. A single electron has no partner, so it blocks a pair of places that the others could use. To break a pair costs at least \(2\Delta\).

The gap depends on the pairs, and the pairs depend on the gap. This gives an equation that \(\Delta\) must satisfy. With a constant attraction \(V\) between electrons within \(\hbar\omega_D\) of the Fermi energy, and \(N_0\) states per unit of energy and spin,

\[
1 = N_0V\int_0^{\hbar\omega_D}\frac{d\xi}{\sqrt{\xi^2 + \Delta^2}} .
\]

For a weak attraction the solution is \(\Delta \approx 2\hbar\omega_D\,e^{-1/N_0V}\). Every electron near the surface now contributes, so the exponent is half of the one that Cooper found for a single pair. The binding is much stronger.

## A worked example

At what temperature does it end? As the metal warms up, some pairs break. The loose electrons block places, the gap shrinks, and breaking becomes easier. The process feeds itself, and at \(T_c\) the gap closes. The calculation gives

\[
k_BT_c \approx 1.13\,\hbar\omega_D\,e^{-1/N_0V} .
\]

Take vibrations with \(\hbar\omega_D/k_B = 400\) K. For \(N_0V = 0.2\) the exponential is \(e^{-5} = 0.0067\), and \(T_c \approx 3\) K. For \(N_0V = 0.3\) it is 0.036, and \(T_c \approx 16\) K. A change in the attraction by half multiplies \(T_c\) by five. That is why it is so hard to predict the temperature for a new material.

The strength of the attraction is not easy to measure. But it drops out if the two results are divided:

\[
\frac{2\Delta}{k_BT_c} = \frac{4}{1.134} \approx 3.53 .
\]

This number should be the same for every weak superconductor, and for tin, aluminium and many others the measured values are close to it. In lead and mercury the attraction is strong, and the ratio is above 4. A refined theory explains this as well.

What does the state look like? The probability that a pair of places is full is

\[
|v|^2 = \tfrac12\left(1 - \frac{\xi}{\sqrt{\xi^2 + \Delta^2}}\right) .
\]

At the Fermi energy it is \(\tfrac12\). At \(\xi = \Delta\) above it is 0.15, and at \(3\Delta\) only 0.03. The sharp edge of the Fermi sea has become soft, over a width of about \(\Delta\), a ten-thousandth of the Fermi energy or so. Everything else in the metal stays as it was.

## What it explained

- **No resistance.** A current is the whole paired state in motion. Slowing it down one electron at a time would cost the gap.
- **Heat.** At low temperature the electrons absorb heat only by breaking pairs. The heat capacity falls as \(e^{-\Delta/k_BT}\), as had been measured.
- **Isotopes.** \(T_c\) is proportional to the frequency of the vibrations, and so to \(1/\sqrt M\) for atoms of mass \(M\).
- **Dirt does not matter.** Impurities spoil the states with definite momentum, but any state can be paired with its reverse in time. So \(T_c\) hardly changes, unless the impurities are magnetic. This is [[anderson-theorem|Anderson's theorem]].

## Beyond metals

The theory needs only fermions and an attraction. It also describes helium-3 below 0.003 K, protons and neutrons in nuclei and in neutron stars, and gases of cold atoms. Superconductors with a high \(T_c\), such as the copper oxides, have pairs and a gap too, but the gap depends on the direction and the attraction must have another origin.

## Where it leads

Single electrons above the gap are the main enemy of [[superconducting-qubits|superconducting qubits]], under the name of [[quasiparticle-poisoning|quasiparticle poisoning]]. As the attraction grows, the theory passes smoothly into the condensation of tightly bound pairs, the [[bcs-bec-crossover|BCS–BEC crossover]]. The equation for the gap is discussed under [[bcs-gap-equation|BCS gap equation]].
