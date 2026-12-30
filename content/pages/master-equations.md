## How does a quantum system forget?

Left entirely alone, a quantum system forgets nothing. Its evolution can be run backwards. Real systems are never alone. An excited atom gives its energy to the light around it, and a superposition fades. Hot things cool, and nothing in our experience runs backwards.

A master equation describes this from the point of view of the system. It does not keep track of the surroundings, only of what they do.

## Leaving out the environment

The system and its [[systemenvironment-coupling|environment]] together follow the [[schrodinger-equation|Schrödinger equation]]. The environment may have \(10^{20}\) parts, and nobody can solve that. Nor is it needed. All predictions for the system are contained in its [[density-operator|density operator]] \(\rho\), which one obtains by summing over everything that the environment might be doing.

The question is how \(\rho\) changes. An exact equation exists, but it needs the whole history. What the system gave to the environment yesterday could come back today. Two assumptions make it simple:

- **Weak coupling.** The system hardly changes the environment. This is the Born approximation.
- **Short memory.** What reaches the environment is spread out so quickly that nothing returns. This is the Markov approximation.

Together they are the [[born-markov-approximation|Born–Markov approximation]]. After it, the change of \(\rho\) depends only on the present \(\rho\).

## The usual form

An equation without memory that always gives sensible probabilities must have one particular form, found in 1976 by Gorini, Kossakowski and Sudarshan and by Lindblad:

\[
\begin{aligned}
\dot\rho = &-\frac i\hbar[H, \rho] \\
&+ \sum_k\Big(L_k\rho L_k^\dagger - \tfrac12\{L_k^\dagger L_k, \rho\}\Big) .
\end{aligned}
\]

The first line is the ordinary evolution. In the second, each operator \(L_k\) stands for one thing the environment can do. The term \(L_k\rho L_k^\dagger\) is the event itself, and the bracket \(\{A, B\} = AB + BA\) keeps the total probability at one. This is the [[lindblad-equation|Lindblad equation]].

## A worked example

Take a qubit that loses its energy at the rate \(\gamma\). The event is the fall from \(\ket1\) to \(\ket0\), so \(L = \sqrt\gamma\,\ket0\bra1\). In a frame that turns with the qubit, the equation becomes two simple ones:

\[
\dot\rho_{11} = -\gamma\,\rho_{11}, \qquad \dot\rho_{01} = -\frac\gamma2\,\rho_{01} .
\]

The first number is the probability of finding the qubit excited. The second measures the superposition. Both decay, the second at half the rate. Let the lifetime be \(T_1 = 1/\gamma = 100\) µs. After 50 µs:

- The probability of being excited has fallen to \(e^{-0.5} = 61\,\%\) of its value.
- The superposition has fallen to \(e^{-0.25} = 78\,\%\).

So a superposition can live at most twice as long as the energy. Usually something else disturbs it too, such as a frequency that wavers without taking any energy. This pure [[dephasing|dephasing]] adds a rate of its own:

\[
\frac{1}{T_2} = \frac{1}{2T_1} + \frac{1}{T_\varphi} .
\]

With \(T_\varphi = 100\) µs as well, \(T_2 = 67\) µs. Laboratories quote \(T_1\) and \(T_2\) for every qubit, and this equation is what the two numbers mean.

## Why things reach a temperature

A warm environment also gives energy back. It lifts the qubit at one rate and lowers it at another, and the ratio of the two is fixed by the temperature:

\[
\frac{\gamma_\uparrow}{\gamma_\downarrow} = e^{-\hbar\omega/k_BT} .
\]

In the end the qubit is excited just as often as the [[thermal-states|thermal state]] requires, whatever state it started from. For a 5 GHz qubit at 50 mK the ratio is 0.8 %. A qubit that was only left to cool is therefore wrong nearly once in a hundred times, before any computation has begun.

## What it costs

For \(n\) qubits, \(\rho\) has \(4^n\) entries. Ten qubits give a million and twenty give a million millions, so solving the equation directly ends early. A way out is to follow single stories: a state that evolves smoothly and jumps at random moments. The average over many such [[quantum-trajectories|quantum trajectories]] is the density operator. In some experiments one can even watch the jumps.

## Where it fails

The assumption of short memory is not always good. In a solid, slow defects remember for a long time. A molecule vibrates about as fast as its electrons move. Then the environment gives information back, and one speaks of [[non-markovian-dynamics|non-Markovian dynamics]]. When several parts of a system touch each other, it can also matter whether the environment acts on each part or on the levels of the whole. The wrong choice can predict heat flowing from cold to hot.

## Where it leads

Dissipation is not always an enemy. If the operators \(L_k\) are chosen well, the environment drives the system into a wanted state and keeps it there. That is [[reservoir-engineering|reservoir engineering]]. The effect of the equation over a fixed time is a [[completely-positive-maps|completely positive map]], and the theory of errors in quantum computers starts from it.

The chapter [Purification and Open Systems](/education/foundations/15-open-systems.html) of Quantum Foundations develops the description of systems that are not alone.
