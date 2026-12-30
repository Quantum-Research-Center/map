## Can the results be fixed in advance?

Two particles are prepared together, sent apart and measured, and their results agree far more often than chance allows. This alone is no mystery. Put a left and a right glove into two boxes, and whoever opens one knows what is in the other. The [[epr-paradox|EPR argument]] suggests that entangled particles are like the gloves: the results were settled at the start, and quantum mechanics fails to mention it.

In 1964 Bell showed that this explanation can be tested. If the results are settled at the start, the correlations obey a limit. Quantum mechanics predicts more, and experiments find more.

## The limit

Alice chooses between two measurements, \(a\) and \(a'\). Far away, Bob chooses between \(b\) and \(b'\). Every result is \(+1\) or \(-1\).

Suppose that each particle carries an answer for either choice, and that Alice's answer does not depend on what Bob chooses. Then in each round there are four numbers \(A, A', B, B'\), each \(\pm1\), though only two of them get measured. Look at

\[
A(B + B') + A'(B - B') .
\]

If \(B\) and \(B'\) are equal, the second bracket is zero and the first is \(\pm2\). If they are opposite, it is the other way round. In every round the expression is \(+2\) or \(-2\), so its average lies between them. Writing \(E\) for the average of a product,

\[
\begin{aligned}
|E(a,b) &+ E(a,b') \\
&+ E(a',b) - E(a',b')| \le 2 .
\end{aligned}
\]

This form is due to Clauser, Horne, Shimony and Holt (1969). Nothing in it refers to quantum mechanics. Each of the four averages can be measured in rounds of its own, provided that the choices are made independently of what the particles carry.

## A worked example

Let the pair be in the [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\), and let each side measure \(\cos\theta\,Z + \sin\theta\,X\) for an angle of its choice. For this state the average of the product is

\[
E = \cos(\theta_A - \theta_B) .
\]

Alice uses \(0^\circ\) and \(90^\circ\), Bob \(45^\circ\) and \(-45^\circ\). Three of the pairs differ by \(45^\circ\) and give \(\cos45^\circ \approx 0.707\). The fourth, \(a'\) with \(b'\), differs by \(135^\circ\) and gives \(-0.707\). With the minus sign in front,

\[
4 \times 0.707 = 2\sqrt2 \approx 2.83 .
\]

The limit is broken by a wide margin. No list of answers prepared in advance can do this.

Noise reduces every correlation by a factor \(v\), and the sum to \(2\sqrt2\,v\). The violation survives as long as \(v > 1/\sqrt2 \approx 0.71\). It does not take many rounds to see it. With 250 rounds for each of the four choices, the statistical error of the sum is about 0.09, so in a perfect experiment the excess of 0.83 stands nine errors above the limit.

## As a game

A referee sends each player a random bit, \(x\) to one and \(y\) to the other. They may not talk. They win if their answer bits are equal, except when \(x = y = 1\), where they must differ.

Whatever the players agree on beforehand, they win at most 3 of the 4 cases. Sharing an entangled pair and measuring at the angles above, they win with probability

\[
\tfrac12 + \tfrac{\sqrt2}{4} \approx 0.854 .
\]

This is the limit of quantum mechanics too, as [[tsirelsons-bound|Tsirelson]] showed: the sum cannot exceed \(2\sqrt2\). Correlations that win every round would still not allow messages to be sent, and why nature stops short of them is an open question.

## The experiments

Clauser and Freedman saw a violation in 1972, and Aspect and co-workers switched the settings during the flight of the photons in 1982. Two gaps remained.

- **Distance.** If one side could learn the other's choice in time, no conclusion follows. The choices and results must be too far apart for a signal at the speed of light.
- **Detection.** If many particles are lost, those that are found might not be typical.

In 2015 three groups closed both in the same experiment. In Delft, Hensen and co-workers used electron spins in diamonds 1.3 km apart and found \(2.42 \pm 0.20\) in 245 rounds. Groups in Vienna and Boulder did it with photons. The 2022 Nobel prize in physics went to Aspect, Clauser and Zeilinger.

## What has been shown

The derivation used a small number of assumptions, and at least one must be false.

- Results are fixed, or at least made probable, by something that the particles carry.
- What happens at one side does not depend on the choice at the other.
- The choices are independent of what the particles carry.

Most physicists give up the idea that results exist before they are measured, or at least locally so. [[bohmian-mechanics|Bohmian mechanics]] keeps definite positions and gives up the second assumption. Giving up the third is called [[superdeterminism|superdeterminism]]. The violation does not show that signals travel faster than light. Each side alone sees a fair coin, whatever the other does.

## Where it leads

What began as a question of philosophy has become a tool. A violation proves that the results were not known to anyone beforehand, so it can certify random numbers and secret keys from devices that nobody has to trust. This is [[device-independent-certification|device-independent certification]]. The game above is the first of the [[nonlocal-games|nonlocal games]]. With three particles a single round can be enough, as the [[ghz-theorem|GHZ theorem]] shows.

The chapter [EPR, Bohm, and Bell Tests](/education/experiments/17-epr-bell.html) of Quantum Experiments treats the measurement and its gaps.
