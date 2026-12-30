## Can players win a game without talking?

Two or three players sit in separate rooms. A referee sends each of them a question, and each has to send back an answer without knowing what the others were asked. They win or lose together, by a rule that was announced beforehand. They may agree on any plan before the game starts, but once it has started they cannot communicate.

Such games are easy to describe and need no physics. That makes them a sharp tool. If players who share entanglement win more often than any plan allows, then entanglement does something that no plan can do. It is the content of a [[bell-inequalities|Bell inequality]], put as a contest.

## What a plan can do

Without entanglement the best the players can do is to fix an answer for each possible question. Rolling dice does not help. A plan with dice is a mixture of fixed plans, and its chance of winning is an average of theirs. One of the fixed plans is at least as good as the average.

So the best chance without entanglement, called the classical value of the game, can be found by going through a finite list. For the CHSH game, the game version of the simplest Bell inequality, it is \(\tfrac34\). With an entangled pair it is about 0.854.

## A worked example

With three players the contrast can be complete. Each gets a bit \(x\), \(y\), \(z\), and the referee uses only the four combinations 000, 011, 101 and 110. The players answer with a sign each, \(+1\) or \(-1\). They win if the product of the signs is

- \(+1\) for the question 000,
- \(-1\) for the other three.

**With a plan.** Let \(a_0, a_1\) be the first player's signs for the questions 0 and 1, and \(b_0, b_1\) and \(c_0, c_1\) those of the others. To win always, they need

\[
\begin{aligned}
a_0b_0c_0 &= +1, \\
a_0b_1c_1 &= -1, \\
a_1b_0c_1 &= -1, \\
a_1b_1c_0 &= -1 .
\end{aligned}
\]

Multiply the four equations. On the left every sign appears twice, so the product is \(+1\). On the right it is \(-1\). No plan satisfies all four. Three can be satisfied, by always answering \(-1\) for instance: the product is then \(-1\) each time, which is wrong only for 000. The classical value is \(\tfrac34\).

**With entanglement.** The players share the state \((\ket{000} + \ket{111})/\sqrt2\). Each player measures \(X\) for the question 0 and \(Y\) for the question 1, and answers with the result. The state satisfies

\[
\begin{aligned}
X \otimes X \otimes X\,\ket\psi &= +\ket\psi, \\
X \otimes Y \otimes Y\,\ket\psi &= -\ket\psi ,
\end{aligned}
\]

and the same with the \(X\) in another place. These are exactly the products required. The players win every time.

Each single answer is a fair coin, so nobody learns from a single result what the others were asked. Only the product is fixed.

If the game is played 50 times, players with the best plan win every round with probability \(0.75^{50}\), about one in two million. Entangled players do it as a matter of course. The argument is due to Greenberger, Horne and Zeilinger, and Mermin gave it this simple form. See the [[ghz-theorem|GHZ theorem]].

## What the referee learns

The point of view can be turned around. A referee who sees the players win more often than the classical value knows that they share entanglement, without having seen their devices. For the CHSH game more is true. If they win with the highest possible frequency, they must share a [[bell-states|Bell state]] and measure it at the known angles, apart from a change of basis. The referee has tested quantum devices by asking questions and reading bits. This is the basis of [[device-independent-certification|device-independent certification]].

## How hard is it to find the best strategy?

For players without entanglement one tries all plans. For entangled players there is no such list, because they may share as many entangled particles as they like. There are two ways to approach the answer. Trying larger and larger systems gives better and better strategies, from below. A series of calculations known as the [[npa-hierarchy|NPA hierarchy]] gives limits from above.

One would expect the two to meet. In 2020 Ji, Natarajan, Vidick, Wright and Yuen showed, in a long proof, that no computer program can decide in general whether a game can be won almost always or at most half of the time. For some games the limits from above and below do not meet. The result is named [[mip-star-re|MIP* = RE]], and it also settled a question of pure mathematics that had been open since 1976.

## Where it leads

Games with a single round and small questions are the simplest case. In [[quantum-communication-complexity|communication complexity]] the players may send messages, and one counts how many bits entanglement can save. The proof that the quantum winning probability has a limit too is [[tsirelsons-bound|Tsirelson's bound]].

The chapter [Bell, Contextuality, and the Limits of Classical Accounts](/education/interpretations/03-bell-and-contextuality.html) of Interpretations of Quantum Mechanics discusses what the games say about the world.
