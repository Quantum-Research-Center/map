## Can you have exactly three photons?

A lamp or a laser never gives a fixed number of photons. If its light is measured again and again, the count varies. A state with exactly three photons is possible, but it has to be made on purpose, and it behaves like no light seen in everyday life. It has energy but no average field.

Such states are named after Vladimir Fock. They are the simplest states to write down and among the harder ones to make.

## Definite number, no phase

A mode of light is a [[quantum-harmonic-oscillator|harmonic oscillator]], and the Fock state \(\ket n\) is its \(n\)th step. It is the state in which a count of the [[photons|photons]] always gives \(n\):

\[
a^\dagger a\,\ket n = n\,\ket n .
\]

All of them can be built from the empty mode by adding photons one at a time,

\[
\ket n = \frac{(a^\dagger)^n}{\sqrt{n!}}\,\ket0 .
\]

An ordinary light wave has a phase: at a given moment its field points up or down. The field operator is proportional to \(a + a^\dagger\), which changes the number by one, so its average in \(\ket n\) is zero at all times. The field is not absent, however. The average of its square grows as \(2n + 1\). A Fock state is like a wave whose strength is known and whose phase is completely open.

Every other state of the mode is a combination \(\sum_n c_n\ket n\). To have a phase, a state must combine different numbers.

## Signs of quantum light

Send light in a Fock state onto a [[beam-splitters|beam splitter]]. The photons divide like tossed coins, but their total is always \(n\). When one detector sees more, the other sees fewer. The state \(\ket1\) gives one click or the other, never both.

The [[wigner-function|Wigner function]] is a map of a state over field strength and phase. For ordinary light it is positive everywhere, like a probability. For \(\ket1\) it is negative at the centre, and for every \(\ket n\) with \(n \ge 1\) it is negative somewhere. Such [[wigner-negativity|negative regions]] mean that no classical random wave can imitate the state.

## A worked example

Fock states are fragile. Suppose that light passes through a piece of glass that loses each photon with probability 1 %. A state of \(n\) photons survives unchanged only if no photon at all is lost:

\[
P = 0.99^n .
\]

- One photon: 99 %.
- Ten photons: 90.4 %.
- One hundred photons: 37 %.

The same holds for light stored between mirrors. If one photon lives for a tenth of a second, the state \(\ket7\) lasts only a seventh of that, about 14 ms. Any of the seven may be the first to go. Afterwards the state is \(\ket6\), and it lasts a little longer. The energy goes down in a staircase, step by step.

This staircase has been seen. In Paris in 2007 atoms were sent one by one through a superconducting cavity that held a microwave field. Each atom acted as a small clock whose rate depended on the number of photons, and none of them absorbed a photon. After many atoms the number was known, up to seven, and it could then be watched as it dropped.

## Making them

One photon is the easy case. An excited atom gives off one, and before it can give off another it has to be excited again. This is a [[single-photon-sources|single-photon source]]. Another way is to make photons [[spontaneous-parametric-down-conversion|in pairs]] and to let the detection of one announce the other.

More photons are put in one after another. A [[superconducting-qubits|superconducting qubit]] is excited, brought into step with a microwave resonator, hands over its energy, and is then excited again. The transfer gets faster with each step, in proportion to \(\sqrt n\), so the timing has to be adjusted:

\[
t_n = \frac{t_1}{\sqrt n} .
\]

The fourth photon takes half the time of the first. This change of speed also serves as a test, since it reveals how many photons are inside. In 2008 a group in Santa Barbara reached six photons in this way. At optical frequencies large Fock states are still out of reach.

## What they are good for

- **Communication.** With one photon in each pulse there is none to spare for an eavesdropper.
- **Computing.** Single photons in many paths are the input of [[boson-sampling|boson sampling]] and of [[linear-optical-quantum-computing|optical quantum computers]].
- **Error correction.** A resonator has many steps, and [[bosonic-codes|bosonic codes]] use this room. In the [[binomial-codes|binomial codes]] one state uses the numbers 0 and 4 and the other uses 2, so that the loss of one photon leaves an odd number and is noticed.
- **Measurement.** Certain states with a fixed total number sense a phase more finely than laser light does, as long as almost no photon is lost.

## Where it leads

Combining all Fock states with the right weights gives [[coherent-states|coherent states]], which look like classical waves. How one atom and one mode trade a photon back and forth is the [[jaynes-cummings-model|Jaynes–Cummings model]]. For many modes, lists of numbers span [[fock-space|Fock space]], the home of every theory in which particles come and go.

The chapter [Bosonic Encodings](/education/hardware/14-bosonic-encodings.html) of Quantum Hardware shows how the many steps of a resonator are used to protect a qubit.
