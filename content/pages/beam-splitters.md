## What does a half-silvered mirror do to one photon?

A half-silvered mirror lets half of a bright beam through and reflects the other half. Turn the light down until [[photons|photons]] arrive one at a time. A photon is never found in halves: a detector in each beam shows that it is in one or the other, each half the time. It looks as if the photon tosses a coin at the mirror. A second mirror shows that it does not.

## The rule

A beam splitter has two inputs, \(a\) and \(b\), and two outputs, \(c\) and \(d\). A photon that enters by one input leaves in a [[superposition|superposition]] of the two outputs. For a balanced splitter, in a common choice of phases,

\[
\ket a \mapsto \frac{\ket c + i\ket d}{\sqrt2}, \qquad
\ket b \mapsto \frac{i\ket c + \ket d}{\sqrt2} .
\]

Being transmitted has the amplitude \(1/\sqrt2\) and being reflected \(i/\sqrt2\).

The factor \(i\) is not decoration. The two inputs are orthogonal, and the splitter loses no light, so it is [[unitary-operators|unitary]] and the two outputs must be orthogonal too. With \(1/\sqrt2\) in all four places they would be the same state. The \(i\) may be moved elsewhere, for example by writing \(-1\) for one of the reflections, but some difference in phase has to remain.

A general splitter transmits with probability \(T\) and reflects with probability \(R = 1 - T\). Its amplitudes are \(\sqrt T\) and \(i\sqrt R\).

## Two in a row

Send the outputs \(c\) and \(d\) into a second balanced splitter. A photon that entered by \(a\) reaches the first output of the second splitter in two ways, transmitted twice or reflected twice:

\[
\tfrac1{\sqrt2}\cdot\tfrac1{\sqrt2} + \tfrac i{\sqrt2}\cdot\tfrac i{\sqrt2} = \tfrac12 - \tfrac12 = 0 .
\]

It never comes out there. All photons take the other output. Had each splitter tossed a coin, both outputs would get half. The photon has not chosen a way at the first splitter, and the second one brings the two ways together.

If one path is made longer, so that it adds a phase \(\varphi\), the probabilities at the two outputs become \(\sin^2(\varphi/2)\) and \(\cos^2(\varphi/2)\). This arrangement is the Mach–Zehnder interferometer, and [[optical-interferometry|optical interferometry]] measures very small changes of length with it.

## A worked example: two photons

Now let one photon enter by each input at the same time, alike in every respect. How often does one leave by each output?

There are two ways: both are transmitted, or both are reflected. Photons that are alike cannot be told apart afterwards, so the two amplitudes add before squaring:

\[
\sqrt T\sqrt T + (i\sqrt R)(i\sqrt R) = T - R .
\]

The probability of one photon in each output is \((T - R)^2\).

- For \(T = R = \tfrac12\) it is 0. The two photons always leave together, by one output or the other. This is the [[hongoumandel-effect|Hong–Ou–Mandel effect]], seen in 1987.
- For \(T = \tfrac23\) and \(R = \tfrac13\) it is \(\tfrac19\).

If the photons differ, say in colour or time of arrival, the two ways could be told apart in principle, and the probabilities add instead: \(T^2 + R^2\). That gives \(\tfrac12\) in the first case and \(\tfrac59\) in the second.

So a count of coincidences measures how much alike two photons are, which is one of the standard tests of a single-photon source. No force acts between the photons. The effect comes only from adding amplitudes.

## The empty input

Usually light enters by one input only, and it is tempting to ignore the other. In quantum optics that is a mistake. Each output is a mixture of both inputs, and the unused one carries the vacuum, whose field is zero on average but not without fluctuations. These enter the interferometer and set the usual limit on its precision, the [[standard-quantum-limit|standard quantum limit]]. Sending [[squeezed-states|squeezed light]] into the empty input lowers the noise. Gravitational-wave detectors do this.

A lost photon can be described in the same way: loss acts like a beam splitter whose second output nobody looks at.

## Building with them

Reck and his co-authors showed in 1994 that beam splitters and phase shifters are enough to build every unitary on any number of light paths. A photon in one of two paths is a qubit, the [[dual-rail-encoding|dual-rail encoding]], and all operations on this one qubit are of this kind.

Two such qubits are harder. A beam splitter never makes one photon act on another, and the Hong–Ou–Mandel effect has to do the work, together with detectors whose results decide what happens next. That is the idea of [[linear-optical-quantum-computing|linear optical quantum computing]]. Without the feedback, many photons in a large random network give a distribution that is believed to be hard to compute, which is the basis of [[boson-sampling|boson sampling]].

## Where it leads

Mixing a weak signal with a strong laser beam on a beam splitter and subtracting the two outputs measures the field of the signal: [[homodyne-detection|homodyne detection]].

The chapter [Mach–Zehnder: Adding Alternatives](/education/experiments/07-interferometer.html) of Quantum Experiments works with the interferometer in detail.
