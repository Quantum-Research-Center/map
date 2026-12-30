## How can electrons attract each other?

Electrons have the same charge and repel. Yet the current in a superconductor is carried by electrons in pairs. Two questions have to be answered. Where does an attraction come from, and how can a very weak one be enough to bind them?

## The attraction

The electrons do not move through empty space but through a crystal of positive ions. An electron passing by pulls the ions towards it a little. Ions are heavy and return slowly. When the electron has long gone, a region with some extra positive charge remains, and a second electron is drawn to it. The two never need to be close together, so their repulsion, which the other electrons screen, matters less.

In the language of quantum mechanics the electrons exchange [[phonons|phonons]], the quanta of the crystal's vibrations. The attraction acts between electrons whose energies lie within about \(\hbar\omega_D\) of the Fermi energy, where \(\omega_D\) is the highest frequency of the vibrations. It is a thin shell: hundredths of an electronvolt, compared with several electronvolts for the whole sea.

## Why weak is enough

In ordinary space a weak attraction does not bind two particles. If the force is below a certain strength, they simply pass each other. In 1956 Cooper asked what happens to two electrons that attract each other above a filled [[fermi-gases|Fermi sea]]. The sea does nothing but occupy its states, which the pair may then not use.

Let the two have opposite momenta, \(\mathbf k\) and \(-\mathbf k\), and opposite spins. Then the attraction can scatter them from any \(\mathbf k\) in the shell to any other, and all these processes help each other. With a constant attraction \(V\), the Schrödinger equation of the pair becomes

\[
1 = V\sum_{\mathbf k}\frac{1}{2\xi_{\mathbf k} + E_b} ,
\]

where \(\xi_{\mathbf k}\) is the energy of an electron above the Fermi energy, and \(E_b\) the energy gained by binding. Near the Fermi energy there are \(N_0\) states for each unit of energy and each spin direction. The sum becomes an integral over the shell:

\[
\begin{aligned}
1 &= N_0V\int_0^{\hbar\omega_D}\!\frac{d\xi}{2\xi + E_b} \\
&= \frac{N_0V}{2}\,\ln\frac{2\hbar\omega_D + E_b}{E_b} .
\end{aligned}
\]

For a weak attraction the solution is

\[
E_b \approx 2\hbar\omega_D\,e^{-2/N_0V} .
\]

There is a solution for every \(V > 0\). The reason is the logarithm: as \(E_b\) goes to zero, the integral grows without limit, so it reaches \(1/N_0V\) however large that is. This happens because there are many states right at the Fermi energy. In empty space the number of states goes to zero at low energy, and the integral stays finite.

So the filled sea, whose electrons take no part in the attraction, makes the pair possible.

## A worked example

Take \(N_0V = 0.3\), a typical value, and vibrations with \(\hbar\omega_D/k_B = 400\) K. Then

\[
\begin{aligned}
e^{-2/0.3} &\approx 0.0013, \\
E_b/k_B &\approx 800\ \mathrm K \times 0.0013 \approx 1\ \mathrm K .
\end{aligned}
\]

The vibrations have energies of hundreds of kelvin, the binding one of about 1 K. This explains why superconductivity in simple metals appears only at a few kelvin. The result is also very sensitive. With \(N_0V = 0.2\) the exponential is \(e^{-10}\), and the binding energy falls to 0.04 K.

There is a mathematical lesson too. The function \(e^{-2/x}\) and all its derivatives vanish at \(x = 0\), so it has no expansion in powers of \(x\). Calculations that treat the attraction as a small correction, order by order, will never find the pair. This is one reason why superconductivity went unexplained for 46 years.

## Not like molecules

The binding is so weak that the pairs are very large. In aluminium the two electrons are more than a thousand nanometres apart, thousands of times the distance between atoms. In the volume of one pair lie the centres of millions of others. It makes no sense to picture them as small molecules moving about.

Cooper's calculation treats one pair above a sea at rest. In a real metal all electrons near the surface pair at once, and each pair depends on the others. The energy for breaking a pair then becomes \(2\Delta\), with a different exponent, \(\Delta \approx 2\hbar\omega_D\,e^{-1/N_0V}\). The step from one pair to all of them was made a year later by Bardeen, Cooper and Schrieffer in the [[bcs-theory|BCS theory]].

## How one knows

A pair has the charge \(2e\). In a superconducting ring the wave of the pairs must fit around the ring, so the magnetic flux through it comes in units of

\[
\frac{h}{2e} = 2.07 \times 10^{-15}\ \mathrm{Wb} .
\]

In 1961 two groups measured this unit and found the 2 in the denominator. For a ring 10 micrometres wide, one unit corresponds to a field of 26 microtesla, about half that of the Earth. See [[flux-quantization|flux quantization]].

A second clue is the mass of the ions. If vibrations bind the pairs, heavier isotopes of the same metal should become superconducting at a slightly lower temperature. In many simple metals they do.

Not all pairs are of this kind. In copper oxides the attraction probably does not come from vibrations, and the pairs have a different shape.

## Where it leads

Electrons are fermions, but a pair counts as a boson in one respect: all pairs can be in the same state. When they are, the metal has a single quantum wave, and that is [[superconductivity|superconductivity]]. In gases of cold atoms the attraction can be increased until the pairs do become molecules, in the [[bcs-bec-crossover|BCS–BEC crossover]].
