## Could the future influence the past?

The laws of motion do not prefer a direction of time. A film of two billiard balls colliding looks as reasonable backwards as forwards. Yet when we explain things we always start from the past: the state now is fixed by what happened before. Retrocausal models drop this habit. In them, what a particle is like today may depend on the measurement it will meet tomorrow.

This sounds wild, and the motive is sober. It could remove the most troubling feature of entanglement.

## The gap in Bell's theorem

A [[bell-inequalities|Bell inequality]] follows from three ideas: results depend on something that the particles carry, nothing at one side depends on the choice made at the other, and what the particles carry does not depend on the choices. Experiments violate the inequality, so one of them fails.

The third is usually defended in one sentence. The particles are made first and the choices come later, so how could the particles depend on them? That is not an extra law of physics. It is the assumption that influences run only forwards in time.

Suppose they may run both ways. Alice's choice affects her particle, back to the moment when the pair was created. There it affects the partner, which carries the influence forwards to Bob. The influence never leaves the paths of the particles, and never moves faster than light. The connection between distant places has been replaced by a connection through the shared past.

## A worked example

Standard quantum mechanics already allows a description that uses both ends. Prepare a [[spin|spin]] as up along \(z\). Later measure it along \(x\) and keep only the runs with the result up. What would a measurement in between have given?

For a measurement with results \(k\), the rule found by Aharonov, Bergmann and Lebowitz in 1964 is

\[
p(k) = \frac{|\braket{f}{k}|^2\,|\braket{k}{i}|^2}{\sum_j |\braket{f}{j}|^2\,|\braket{j}{i}|^2} ,
\]

where \(\ket i\) is the state prepared and \(\ket f\) the state found at the end. Here \(\ket i = \ket{\uparrow_z}\) and \(\ket f = \ket{\uparrow_x}\).

- **Along the first axis,** \(z\). Only up is compatible with the preparation, so \(p = 1\).
- **Along the last axis,** \(x\). Only up is compatible with the final result, so \(p = 1\) again.
- **Halfway between.** Up along this axis is at \(45^\circ\) from both, and each factor is \(\cos^2 22.5^\circ = 0.854\). Then \(p = 0.854^2/(0.854^2 + 0.146^2) \approx 0.97\).

In the runs that were kept, a measurement of \(z\) and one of \(x\) would each have had a certain result, although no quantum state has both values sharp. The past alone does not give this, and neither does the future. Both together do.

This is not a proof of anything. The runs were selected after the fact, and sorting any records by their ending makes the past appear to know the future. The formula follows from the usual rules. But it shows that a description treating beginning and end alike is possible, and retrocausal models take it literally.

## Why it cannot be used

If a choice made tomorrow has effects today, one might send warnings. Retrocausal models have to forbid this, and they do it in the way quantum mechanics does. The state of the particle before the measurement is not accessible. Any attempt to read it is itself a measurement, and becomes the next "future" that the particle meets. What can be observed at any moment depends only on the past.

## Objections

- **Fine-tuning.** Wood and Spekkens argued in 2015 that every causal explanation of Bell violations, retrocausal ones included, has a flaw in common. The influences exist but conspire so that they can never be used to signal. A good explanation should not need such a coincidence. Defenders reply that a symmetry could be the reason.
- **Loops.** If the future acts on the past and the past on the future, a story may contradict itself. Models avoid this by demanding a consistent history as a whole, so that nothing "happens" step by step. Some find that this explains nothing any more.
- **No complete theory.** There are detailed models for a pair of entangled particles. There is none that covers all of quantum mechanics.

So far no experiment can decide, since the models are built to agree with the standard predictions.

## Where it leads

The closest relative is [[superdeterminism|superdeterminism]]. It also lets the particles depend on the choices, but through a common cause in the distant past and not through the future. [[bohmian-mechanics|Bohmian mechanics]] keeps the usual direction of time and accepts influences at a distance. Together they show which prices are on offer for a picture of what happens between measurements.

The chapter [Bell, Contextuality, and the Limits of Classical Accounts](/education/interpretations/03-bell-and-contextuality.html) of Interpretations of Quantum Mechanics compares the assumptions.
