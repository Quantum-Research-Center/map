## Can light compute?

Most qubits have to be kept still, cold and in the dark. A photon is the opposite. It moves at the speed of light, does not mind room temperature, and passes through kilometres of glass without its state being disturbed. For sending quantum information there is no serious rival.

For computing, its strength becomes a weakness. A photon is undisturbed because it takes no notice of anything, including other photons.

## Three ways to write a qubit

One [[photons|photon]] carries a [[qubits|qubit]] if it has two clearly different possibilities:

- **Polarization.** The field vibrates horizontally or vertically. A thin plate of crystal turns one into the other.
- **Path.** The photon is in the upper or the lower of two channels. This is the [[dual-rail-encoding|dual-rail]] form used on optical chips.
- **Time.** The photon is early or late. Such [[time-bin-encoding|time bins]] survive long fibres, where polarization drifts.

In each case the two possibilities can be combined, as in \(\alpha\ket H + \beta\ket V\). Gates on one qubit are simple and very exact. For the path, a [[beam-splitters|beam splitter]] mixes the two channels and a short delay changes their phase, and every operation can be composed of these.

## A useful kind of error

The main fault of a photonic qubit is that it disappears. A lost photon leaves no wrong answer behind, only a missing one. Since every qubit is supposed to hold exactly one photon, the detectors notice the loss. Errors whose place is known are easier to correct than hidden ones, and codes tolerate many more of them.

Losses do add up. If each photon arrives with probability 95 %, then all of 20 arrive in 36 % of the trials. With 99 % and 50 photons it is 61 %.

In a fibre the loss is about 0.2 dB per kilometre:

- After 50 km, 10 % of the photons are left.
- After 100 km, 1 %.
- After 500 km, one in ten billion.

Copying them on the way is forbidden by the [[no-cloning-theorem|no-cloning theorem]]. Going further needs [[quantum-repeaters|quantum repeaters]] or a satellite.

## Two photons that ignore each other

A gate such as the controlled-NOT requires that one qubit changes what happens to the other. In glass or in empty space photons pass through each other. Materials in which one photon noticeably changes the path of another are rare and lose light.

But when two equal photons meet at a balanced beam splitter, they always leave together. This [[hongoumandel-effect|Hong–Ou–Mandel effect]] is not a force, only interference. In 2001 Knill, Laflamme and Milburn showed that together with extra photons and detectors it is enough. The measurement of the extra photons does what the missing force cannot. The gate succeeds only sometimes, but the detectors say when.

## A worked example

In the original scheme a two-qubit gate succeeds with probability \(\tfrac1{16}\). Ten gates in a row would all succeed with the probability

\[
\Big(\frac1{16}\Big)^{10} \approx 10^{-12} .
\]

A computation cannot be built in that way. The remedy is to try the gate beforehand on photons that are not yet part of the computation, and to bring it in by [[quantum-teleportation|teleportation]] when it has worked. If 100 copies of the attempt run side by side, the chance that none succeeds is

\[
\Big(\frac{15}{16}\Big)^{100} \approx 0.16\,\% .
\]

So a nearly certain gate is possible, at the price of a hundredfold effort, fast switches and a place where photons can wait. This is why estimates for optical computers speak of very large numbers of components.

Newer designs avoid gates altogether. They make many small entangled groups of a few photons and join them by measuring pairs. This is [[fusion-based-quantum-computing|fusion-based computing]], a relative of [[measurement-based-computation|computing by measurement]].

## Making and catching them

A perfect source would give exactly one photon at each push of a button, always of the same shape and colour. [[quantum-dots|Quantum dots]] in small cavities come near. The other common way makes [[spontaneous-parametric-down-conversion|pairs]] at random moments and uses one photon to announce the other.

The best detectors are thin [[superconducting-nanowire-detectors|superconducting wires]] that lose their superconductivity for a moment when a photon arrives. They notice well over 90 % of the photons, but need temperatures of a few kelvin. So an optical quantum computer still has a refrigerator, although a small one.

## What has been done

Photons were the first carriers of [[quantum-key-distribution|quantum keys]], of teleportation and of the tests of [[bell-inequalities|Bell's inequalities]]. In computing they have shown their strength in one special task. In [[boson-sampling|boson sampling]] many photons run through a network of beam splitters, and the pattern in which they come out is hard to calculate. Experiments of this kind claim to have gone beyond classical computers, and classical methods have caught up with some of them. The task has no known use of great importance.

## Where it leads

Almost all plans for joining quantum computers use photons as messengers. That needs [[spin-photon-interfaces|interfaces between light and matter]], [[quantum-memories|memories]] and, for superconducting machines, [[quantum-transduction|converters]] from microwaves to light. How the universal scheme works in detail is described under [[linear-optical-quantum-computing|linear optical quantum computing]].

The chapter [Photonic Computation](/education/hardware/13-photonic-computation.html) of Quantum Hardware goes through the components and the designs.
