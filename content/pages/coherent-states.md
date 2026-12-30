## Which quantum state looks like a wave?

A radio wave has a definite strength and a definite phase. In quantum mechanics that cannot be exactly true, because the two belong to observables that do not commute. And the states with a definite energy look nothing like a wave: their average field is zero for ever.

Some state must come close, since radio works. It was found by Schrödinger in 1926 for the oscillator, and in 1963 Roy Glauber made it the basis of the quantum theory of light.

## A displaced vacuum

Take the lowest state of a [[quantum-harmonic-oscillator|harmonic oscillator]], a small round cloud of uncertainty at the origin, and push it away from the centre without changing its shape. The result is a coherent state \(\ket\alpha\). The complex number \(\alpha\) says how far and in which direction, so its size is the strength of the wave and its angle is the phase.

The state is also defined by an equation. Taking a photon away does not change it:

\[
a\,\ket\alpha = \alpha\,\ket\alpha .
\]

As time passes, \(\alpha\) turns around the origin at the frequency of the light, and the cloud keeps its shape. The average field swings just as the classical field would. Position and momentum are both as sharp as the [[uncertainty-relations|uncertainty relation]] permits together, with equal shares.

## How many photons?

Written in terms of the [[fock-states|Fock states]],

\[
\ket\alpha = e^{-|\alpha|^2/2}\sum_{n=0}^{\infty}\frac{\alpha^n}{\sqrt{n!}}\,\ket n .
\]

The number of photons is uncertain. It follows the Poisson distribution, the same law as raindrops falling on a tile, with

\[
\bar n = |\alpha|^2, \qquad \Delta n = \sqrt{\bar n} .
\]

Relative to the mean, the spread \(1/\sqrt{\bar n}\) shrinks as the light gets stronger. With \(10^{16}\) photons it is one part in a hundred million, and the light looks perfectly steady. The remaining flicker is shot noise. It limits the accuracy of every measurement with ordinary laser light, the [[standard-quantum-limit|standard quantum limit]].

## A worked example

Take \(\alpha = 2\), a pulse with four photons on average.

- The probability of finding no photon is \(e^{-4} = 1.8\,\%\).
- Three and four photons are equally likely, at 19.5 % each.
- The spread is \(\Delta n = 2\), and 80 % of all counts lie between 2 and 6.

Now let a filter absorb half of the light. A Fock state would become a random mixture of numbers. The coherent state stays a coherent state with a smaller \(\alpha\):

\[
\ket\alpha \to \ket{\sqrt{\eta}\,\alpha}, \qquad \eta = \tfrac12 .
\]

The new mean is 2 photons, and nothing else has changed. This toughness is the reason why laser light and radio waves arrive in good order after great losses, and why quantum effects are so easily missed.

## Never quite distinct

Two different coherent states are never perfectly distinguishable. Their overlap is

\[
|\braket{\alpha}{\beta}|^2 = e^{-|\alpha-\beta|^2} .
\]

For \(\alpha = 2\) and \(\beta = -2\), two waves of opposite phase, this is \(e^{-16} \approx 10^{-7}\): distinct for all practical purposes. For \(\pm0.3\) it is 70 %. Weak pulses with different phases can therefore carry secret keys, since an eavesdropper cannot read them with certainty. This is the principle of [[continuous-variable-qkd|key distribution with continuous variables]].

Because they overlap, the coherent states are more than enough to describe all states of light. Any state can be written as a sum over coherent states with a weight \(P(\alpha)\), the [[glauber-sudarshan-p|Glauber–Sudarshan function]]. If the weight is an ordinary probability, the light is a random mixture of classical waves. If it is not, the light is called nonclassical. This is the usual dividing line between classical and quantum light.

## Cats

A superposition of two opposite waves,

\[
\frac{1}{\sqrt N}\,\big(\ket\alpha + \ket{-\alpha}\big) ,
\]

with \(N\) a number that sets its length to one, is a [[schrodinger-cat-states|Schrödinger cat state]]: a field that points up and down at once. It holds only even numbers of photons, because the odd terms cancel. Losing one photon turns even into odd, which can be measured. [[cat-codes|Cat codes]] use this to protect a qubit in a microwave resonator.

A single lost photon is enough to spoil the superposition, though each of the two waves alone would hardly notice. The larger the cat, the faster this happens. That is one of the cleanest examples of [[decoherence|decoherence]], and it shows why we meet waves in daily life but not superpositions of them.

## Where it leads

The device that produces these states is the [[laser|laser]]. Squeezing the round cloud into an ellipse gives [[squeezed-states|squeezed states]], which make one property sharper at the cost of the other and are used in the detectors of gravitational waves. The field of a coherent state is read out by [[homodyne-detection|homodyne detection]].

The chapter [Infinite Dimensions](/education/foundations/16-infinite-dimensions.html) of Quantum Foundations treats position and momentum, for which these are the most nearly classical states.
