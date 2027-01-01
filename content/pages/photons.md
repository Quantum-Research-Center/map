## Is light made of particles?

Light bends around corners, and two beams can cancel each other, as waves do. Yet a sensitive detector in very weak light does not show a faint, steady glow. It clicks, and each click is a whole event at one place. Turning the light down makes the clicks rarer, not smaller.

The two sides fit together once the electromagnetic field itself is treated by quantum mechanics. A photon is not a small ball. It is one step of energy in a wave.

## One step of a field mode

Between two mirrors light can vibrate only in certain patterns, called modes, each with its own frequency. A mode behaves like a weight on a spring: the electric field takes the place of the position, the magnetic field that of the momentum. So its energies are those of the [[quantum-harmonic-oscillator|quantum harmonic oscillator]],

\[
E_n = \hbar\omega\big(n + \tfrac12\big), \qquad n = 0, 1, 2, \dots
\]

The number \(n\) is the number of photons in the mode. Every photon of a mode brings the same energy \(\hbar\omega\). In a beam, which travels in one direction, it also carries the momentum \(\hbar\omega/c\), though it has no mass; between the mirrors the wave runs both ways and the momentum averages to zero. With \(n = 0\) the mode is empty but keeps half a step of energy.

The wave tells where a photon may be found, and the photon number tells how many clicks there can be. When a single photon meets a [[beam-splitters|beam splitter]], the wave goes both ways, but only one of two detectors clicks.

## What counts as proof

Einstein proposed light quanta in 1905 to explain how light frees electrons from a metal. The [[photoelectric-effect|photoelectric effect]] is often called the proof of photons. It is weaker than that. A classical wave acting on quantum atoms explains most of what is seen.

A better test asks whether light can be split. Send it onto a beam splitter with a detector on each side. A classical wave is divided, so both detectors sometimes click together, at least as often as chance would have it. A single photon can set off only one of them. In 1977 Kimble, Dagenais and Mandel looked at the light of single atoms and found that two clicks at the same moment were rarer than chance. No classical wave does that. The effect is called antibunching and is measured by the [[second-order-coherence|second-order coherence]].

## A worked example

A red laser pointer gives 1 mW at a wavelength of 633 nm.

- One photon has the energy \(hc/\lambda = 3.1 \times 10^{-19}\) J, or 1.96 eV.
- The beam carries \(3.2 \times 10^{15}\) photons each second. With so many, the steps cannot be noticed.

Now weaken a pulsed laser until a pulse holds 0.1 photons on average. The number in each pulse is random and follows the Poisson distribution:

- No photon: 90.5 % of pulses.
- One photon: 9.0 %.
- Two or more: 0.47 %.

So about one in twenty of the pulses that are not empty holds more than one photon. A weak laser is not a source of single photons, however weak it is. For [[quantum-key-distribution|secret keys]] this matters, because an eavesdropper could keep one photon of a pair and send the other on. The remedies are [[decoy-state-protocols|decoy states]] or true [[single-photon-sources|single-photon sources]].

## Hot and cold modes

Everything warm gives off light, so a mode left to itself need not be empty. At the temperature \(T\) it holds on average

\[
\bar n = \frac{1}{e^{\hbar\omega/k_BT} - 1}
\]

photons. This formula, found by Planck in 1900 for [[blackbody-radiation|the glow of hot bodies]], was the beginning of quantum theory. It gives very different answers for different frequencies:

- Visible light at room temperature: about \(10^{-35}\). The mode is empty for every purpose.
- Microwaves of 5 GHz at room temperature: about 1250 photons.
- The same microwaves at 20 mK: about 6 in a million.

This is why [[photonic-qubits|optical photons]] can carry quantum information through a warm glass fibre, while a [[superconducting-qubits|superconducting processor]], which works with microwaves, has to be cooled almost to absolute zero.

## Carrying information

A photon has several properties that can hold a [[qubits|qubit]]: the direction in which its field vibrates, which of two paths it takes, or whether it comes early or late. Photons travel at the highest possible speed and hardly disturb one another. The same reserve is a drawback for computing, since a gate needs two qubits that affect each other.

Losing them is easy, and most detectors destroy a photon in order to see it. Noticing a photon without absorbing it is possible, and has been done with atoms that cross a cavity one at a time.

## Where it leads

States with an exact number of photons are the [[fock-states|Fock states]]. Light from an ideal laser is instead a [[coherent-states|coherent state]], in which the number is uncertain. The same picture, a field whose steps are particles, holds for electrons and all other matter, and is the subject of [[quantum-fields|quantum fields]].

The chapter [Single Photons and Coincidences](/education/experiments/06-photon-counting.html) of Quantum Experiments shows how clicks at two detectors tell one photon from many.
