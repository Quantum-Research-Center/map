## Why are all electrons exactly alike?

Two coins from the same mint differ a little when looked at closely. Two electrons do not, wherever they come from and however old they are. There is no known way to tell them apart, even in principle.

Quantum field theory has a short explanation. There is one electron field, filling all of space, and every electron is a ripple in it. Two ripples of the same kind on the same pond are alike because it is the same water.

## Why particles are not enough

Ordinary quantum mechanics describes a fixed number of particles. Relativity does not allow that. Mass is a form of energy, so a hard enough collision turns motion into new particles. Squeezing a particle into a small space does it too: the [[uncertainty-relations|uncertainty relation]] then gives it a large momentum, and below the length \(\hbar/mc\) the energy is enough to make more particles. For an electron this length is \(3.9 \times 10^{-13}\) m, smaller than an atom but larger than a nucleus.

There is a second reason. No signal may travel faster than light. This is hard to arrange with wavefunctions of single particles. With fields it is one condition: measurements at two points that light cannot connect must commute, so neither affects the other.

## A field is many oscillators

A field has a value at every point of space. A quantum field has an operator at every point. This sounds hopeless, but a field that does not act on itself separates into waves, and each wave, with its wave number \(k\), is one [[quantum-harmonic-oscillator|harmonic oscillator]] with the frequency

\[
\hbar\omega_k = \sqrt{(\hbar ck)^2 + (mc^2)^2} .
\]

This is Einstein's relation between energy, momentum and mass. The steps of the oscillator are the particles: step \(n\) means \(n\) particles with momentum \(\hbar k\). The operators that go up and down a step are the [[creation-and-annihilation-operators|creation and annihilation operators]], and the field is a sum of them over all waves.

For the electromagnetic field \(m = 0\), and the particles are [[photons|photons]]. For electrons the operators follow the rule of [[fermions|fermions]], so no wave holds more than one electron of each spin.

## Empty space

The vacuum is the state in which every oscillator is on its lowest step. That is not the same as nothing. The average field is zero, but its square is not, as for an oscillator at rest that still trembles. These [[vacuum-fluctuations|vacuum fluctuations]] have visible effects. Two uncharged metal plates 1 µm apart attract each other with a pressure of about 0.0013 Pa, and at 100 nm with 13 Pa, because the space between them holds fewer waves than the space outside. This is the [[casimir-effect|Casimir effect]].

Adding up half a step for every wave gives an infinite energy. As long as only differences count, it can be left out. Gravity responds to all energy, though, and why the vacuum weighs so little is the [[cosmological-constant-problem|cosmological constant problem]]. It is unsolved.

## A worked example

Forces, too, come from fields. Two particles act on each other by passing a disturbance of a field between them. If the particles of that field have the mass \(m\), the force dies away as

\[
\frac{e^{-r/R}}{r}, \qquad R = \frac{\hbar}{mc} .
\]

With \(\hbar c = 197\) MeV fm the range follows from the mass:

- Photon, \(m = 0\): the range is infinite, and the energy falls as \(1/r\). This is Coulomb's law.
- Pion, \(mc^2 = 140\) MeV: \(R = 1.4\) fm.
- W boson, \(mc^2 = 80\,400\) MeV: \(R = 0.0025\) fm.

In 1935 Yukawa used the relation the other way round. The force that holds nuclei together was known to reach about 2 fm, so he predicted a particle of around 100 MeV. The pion was found in 1947. The third line explains why the weak force, which lets nuclei decay, is felt only at distances far smaller than a proton.

## How well does it work?

The magnetism of the electron is the most precise test. The [[dirac-equation|Dirac equation]] gives exactly 1 in suitable units. Letting the electron act on the surrounding fields changes this slightly. The value measured in 2023 is

\[
1.001\,159\,652\,180\,59 ,
\]

with an uncertainty of 13 in the last two digits. Theory agrees to about one part in a trillion, as far as the constants that enter it are known.

Fields that act on each other can rarely be solved exactly. One expands in small steps, each drawn as a [[feynman-diagrams|Feynman diagram]], or puts space and time on a grid in a computer. Many intermediate results are infinite, and [[renormalization|renormalization]] is the method for drawing finite predictions from them.

## Beyond particle physics

The same mathematics describes waves in a solid. Vibrations of a crystal have steps called [[phonons|phonons]], and those of a magnet are [[magnons|magnons]]. There the field is not fundamental: it stands for many atoms seen from far away. Whether the electron field stands for something deeper is not known.

## Where it leads

One way to turn a classical field into a quantum one is [[canonical-quantization|canonical quantization]], another is the [[path-integral-quantization|path integral]]. Fields with a hidden freedom of description give the forces of nature, through [[gauge-symmetry|gauge symmetry]]. Quantum fields in curved space lead to [[hawking-radiation|the radiation of black holes]].

The chapter [Infinite Dimensions](/education/foundations/16-infinite-dimensions.html) of Quantum Foundations prepares the ground for systems with endlessly many states.
