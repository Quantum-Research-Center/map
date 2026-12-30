## Is quantum mechanics the whole story?

A theory that gives only probabilities may be a summary of something finer. Weather forecasts give probabilities because nobody knows every current of air, not because the air is undecided. In 1935 Einstein, Podolsky and Rosen argued that quantum mechanics must be of this kind. They did not say that it is wrong. They said that it leaves something out, and they used the theory's own predictions to show it.

## The argument

It rests on a criterion that sounds harmless. If the value of a quantity can be predicted with certainty without disturbing the system in any way, then the quantity has that value, whether or not anyone looks. EPR called it an element of reality.

Now take two particles prepared together and sent far apart. In the simplest version, due to Bohm (1951), they are two spins in the state

\[
\ket{\Psi^-} = \frac{\ket{01} - \ket{10}}{\sqrt2} .
\]

This state looks the same in every direction: measured along the same axis, whichever it is, the two spins give opposite results.

- Alice measures \(Z\) on hers. She can now predict \(Z\) on Bob's with certainty. Nothing travelled to Bob's spin, so by the criterion its \(Z\) had a value.
- She might have measured \(X\) instead, and would then have predicted \(X\) on Bob's spin. So its \(X\) had a value too.
- Her choice cannot have changed what was true at Bob's place. Both values were there.

But \(X\) and \(Z\) are not [[compatible-observables|compatible]], and no quantum state gives a value to both. So the quantum state does not say everything there is to say.

The original version used position and momentum. The difference \(x_1 - x_2\) and the sum \(p_1 + p_2\) commute, since

\[
[x_1 - x_2,\; p_1 + p_2] = i\hbar - i\hbar = 0 ,
\]

so a state can have both sharp. Measuring \(x_1\) then tells \(x_2\), and measuring \(p_1\) tells \(p_2\).

## What Alice cannot do

It may seem that Alice changes Bob's spin from afar. Bob cannot notice anything of the kind. If she measures \(Z\), his spin is in \(\ket0\) or \(\ket1\), each half of the time. If she measures \(X\), it is in \(\ket+\) or \(\ket-\), each half of the time. Both mixtures have the same [[density-operator|density operator]], \(I/2\), and give the same statistics in every measurement. Her choice shows only when the two lists of results are brought together. This is the [[no-signalling-principle|no-signalling principle]].

## Two answers

Bohr replied in the same year. The arrangement for measuring \(Z\) and the one for measuring \(X\) exclude each other, and in his view it makes no sense to combine what would have happened in one with what happened in the other. Einstein's reply was that this makes reality at one place depend on a choice made at another.

For almost thirty years the matter seemed to be one of taste, since both sides agreed on every prediction. It was not. If Bob's particle carries values, then something can be calculated about them.

## A worked example

Try to give EPR what they ask for. Let each pair carry a hidden list: a value for \(Z\) and a value for \(X\) on Alice's particle, and the opposite values on Bob's. There are four possible lists,

\[
(z, x) = (+,+),\ (+,-),\ (-,+),\ (-,-) ,
\]

and each pair gets one of them with probability \(\tfrac14\).

Compare with quantum mechanics.

- Both measure \(Z\): opposite results, each sign half of the time. Quantum mechanics says the same.
- Both measure \(X\): the same again.
- One measures \(Z\), the other \(X\): in the lists the two are independent, so all four combinations have probability \(\tfrac14\). In the quantum state, knowing \(Z\) leaves \(X\) completely open, and again it is \(\tfrac14\).

The lists reproduce everything. With only these two directions nobody can prove EPR wrong, and hidden values are a perfectly good explanation. This is why the paradox stayed a matter of opinion for so long.

It also shows where to look. The agreement depends on directions that are either equal or at right angles. Bell looked at the angles in between, where the correlation is \(-\cos\theta\), and found that no lists of any kind can reproduce it. The argument is on the page on [[bell-inequalities|Bell inequalities]].

## Testing it in the laboratory

Perfect correlation exists only on paper. Reid (1989) asked how good it has to be. If Alice's results let her infer Bob's position with an error \(\Delta_x\), and in other runs his momentum with an error \(\Delta_p\), the situation is that of EPR when

\[
\Delta_x\,\Delta_p < \frac\hbar2 ,
\]

because no single quantum state of Bob's particle could be that sharp in both. Light can meet this condition. Two beams made by [[squeezed-states|squeezing]] with strength \(r\) have the product \((\hbar/2)/\cosh 2r\), which for \(r = 1\) is 0.27 of the limit. Ou and co-workers first met it in 1992.

## Where it leads

Einstein's starting point, that what is real here does not depend on choices made there, is the assumption that Bell's theorem tests, and experiments have decided against the combination he hoped for. The idea that Alice can choose which family of states Bob's particle belongs to is now called [[quantum-steering|steering]]. The perfect correlations in two directions, once a puzzle, are used in [[e91-protocol|key distribution]] to show that nobody else knows the results.

The chapter [EPR, Bohm, and Bell Tests](/education/experiments/17-epr-bell.html) of Quantum Experiments follows the argument to the laboratory.
