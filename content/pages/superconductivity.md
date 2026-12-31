## Why do some metals lose all resistance?

In 1911 Kamerlingh Onnes cooled mercury with liquid helium and measured its resistance. At 4.2 K it did not become small. It vanished. A current started in a superconducting ring keeps flowing without a battery, and careful measurements put the time in which it would fade at more than 100,000 years.

In an ordinary metal, resistance arises because electrons collide with vibrations and impurities, and lose their direction one at a time. It is hard to see how all these collisions could stop. They do not need to stop. In a superconductor the electrons no longer act one at a time.

## More than a perfect conductor

In 1933 Meissner and Ochsenfeld found a second property. Cool a metal in a magnetic field. When it becomes superconducting, it pushes the field out.

A metal that merely conducted perfectly would not do this. It would resist any change of the field and so keep whatever field was inside. The superconductor reaches the same state whatever came first, the cold or the field. So it is a state of matter in its own right, as ice is, and not just a metal with an unusual resistance.

## One wave for all electrons

Below the critical temperature \(T_c\), electrons near the Fermi energy form [[cooper-pairs|pairs]]. All pairs are in the same state, described by one common wave

\[
\psi = \sqrt{n_s}\,e^{i\theta} ,
\]

where \(n_s\) is the density of pairs and \(\theta\) a phase that is the same, or varies smoothly, over the whole piece of metal. A single electron has a phase too, but here some \(10^{20}\) of them share one. Both properties follow.

**The current.** In quantum mechanics a current flows where the phase changes from place to place. To slow down a single pair would mean taking it out of the common state. This costs energy, since breaking a pair takes at least \(2\Delta\), the gap. At low temperature and moderate current the collisions cannot supply it. And the current as a whole can only fall if the phase of all pairs changes together.

**The field.** The current also depends on the magnetic field. Where the phase is uniform,

\[
\mathbf j = -\frac{ne^2}{m}\,\mathbf A ,
\]

with the density \(n\) of the paired electrons and the vector potential \(\mathbf A\) of the field. Together with the laws of magnetism this makes the field fall off inside the metal as \(e^{-x/\lambda}\), with

\[
\lambda = \sqrt{\frac{m}{\mu_0\,n e^2}} .
\]

The formula gives 10 to 40 nanometres for simple metals. Measured values are usually larger, up to several hundred. Currents in this thin skin cancel the field in the interior.

## A worked example

Aluminium becomes superconducting at \(T_c = 1.2\) K. The [[bcs-theory|BCS theory]] relates the gap at low temperature to \(T_c\), the same for all simple superconductors:

\[
2\Delta = 3.53\,k_BT_c .
\]

This gives \(2\Delta = 0.365\) meV. Light with this energy has a frequency of \(2\Delta/h \approx 88\) GHz. Slower oscillations cannot break a pair and pass without loss. [[superconducting-qubits|Superconducting qubits]] are often made of aluminium and work at about 5 GHz, well below. They are cooled to about 0.02 K, sixty times colder than \(T_c\), so that in equilibrium there would be practically no broken pairs at all. Some are found all the same, and where they come from is a question for [[quasiparticle-poisoning|current research]].

A second check concerns the cause. If vibrations of the ions bind the pairs, \(T_c\) should change with the mass \(M\) of the atoms, as \(1/\sqrt M\). For mercury with the average mass 199.5, \(T_c\) is 4.185 K. For the mass 203.4 one then expects

\[
4.185\ \mathrm K \times \sqrt{\frac{199.5}{203.4}} = 4.145\ \mathrm K ,
\]

and 4.146 K was measured in 1950. The electrons are the same in both. The difference comes from the nuclei, which pointed to the vibrations seven years before the theory was complete.

## Limits

Superconductivity ends above \(T_c\), and also in a strong magnetic field or with too large a current, because each adds energy until the paired state is no longer the better one. Many useful materials, called type II, give way gradually. They let the field in through thin tubes, each with one [[flux-quantization|quantum of flux]], and stay superconducting in between. The magnets of medical scanners are made of these.

## What is not understood

In 1986 Bednorz and Müller found superconductivity in a copper oxide, at a temperature higher than in any material known before. Related compounds reach about 135 K at normal pressure, and [a 2026 preprint](https://arxiv.org/abs/2603.12437) reports 151 K in one that was squeezed and then released. Both are well above the boiling point of liquid nitrogen at 77 K. Their electrons are paired too, but vibrations alone do not seem to explain it, and there is no accepted theory. Compounds rich in hydrogen come closer to room temperature, about 250 K, but only at pressures of more than a million atmospheres, and in them the vibrations do seem to be the cause. Claims of superconductivity at room temperature and normal pressure have not been confirmed.

## Where it leads

Two superconductors separated by a thin barrier have two phases, and their difference drives a current through the barrier. This is the [[josephson-effect|Josephson effect]], the basis of the most precise voltage standards and of superconducting qubits. The way in which the common phase makes the magnetic field short-ranged is also the pattern for the [[higgs-mechanism|Higgs mechanism]] in particle physics.

The chapter [Superconducting Circuits](/education/hardware/08-superconducting-circuits.html) of Quantum Hardware shows how such metals become qubits.
