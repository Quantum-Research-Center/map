## Is the Moon there when nobody looks?

An electron can be in a superposition of two places. A cat is never found in a superposition of alive and dead. One explanation is practical: large things are hard to isolate, and their superpositions decay at once. Another is that quantum mechanics stops being true somewhere on the way from electrons to cats. In 1985 Leggett and Garg proposed a test that could tell the difference, using a single object and measurements at different times.

## Two assumptions

The view to be tested is called macrorealism. It says two things about a large object that can be in either of two states.

- **It is always in one of them,** whether or not anyone looks.
- **One can find out which without disturbing it,** at least in principle.

Everyday things satisfy both. A coin under a cup shows heads or tails, and lifting the cup carefully does not turn it.

## The inequality

Let \(Q = \pm1\) say in which state the object is, and consider three times. If it always has a value, there are three numbers \(Q_1, Q_2, Q_3\). Look at

\[
Q_1Q_2 + Q_2Q_3 - Q_1Q_3 .
\]

If all three are equal, this is \(1 + 1 - 1 = 1\). If \(Q_2\) differs from the other two, it is \(-1 - 1 - 1 = -3\). If \(Q_1\) or \(Q_3\) is the odd one out, it is 1 again. It is never more than 1, so for the averages \(C_{ij}\) of the products

\[
C_{12} + C_{23} - C_{13} \le 1 .
\]

The averages are measured in three separate series of runs, each with measurements at only two of the times. This is where the second assumption is needed: leaving out a measurement, or adding one, must not change the rest.

The structure is that of a [[bell-inequalities|Bell inequality]], with distance in space replaced by separation in time.

## A worked example

Take a two-state system that oscillates between its states, such as a [[spin|spin]] in a magnetic field, with frequency \(\omega\). Quantum mechanics gives for two measurements separated by a time \(\tau\)

\[
C(\tau) = \cos\omega\tau .
\]

Choose equal steps with \(\omega\tau = 60^\circ\). Then \(C_{12} = C_{23} = \cos60^\circ = \tfrac12\), and \(C_{13} = \cos120^\circ = -\tfrac12\). The sum is

\[
\tfrac12 + \tfrac12 + \tfrac12 = \tfrac32 .
\]

The limit is exceeded by half. This is also the largest value that a two-state system can reach.

Now let the oscillation decay, so that the correlation shrinks by a factor \(v\) for each step. The sum becomes \(v + \tfrac12v^2\), which exceeds 1 only if

\[
v > \sqrt3 - 1 \approx 0.73 .
\]

If more than about a quarter of the correlation is lost in one step, the system behaves as macrorealism demands. This is how [[decoherence|decoherence]] makes the world look classical: the superpositions are still allowed, but they do not live long enough to be noticed.

## The weak point

A violation shows that one of the two assumptions is wrong. A defender of macrorealism can always choose the second. The object had a definite state, but the measurement was clumsy and disturbed it.

In a Bell test the corresponding way out is closed by distance, since no influence can travel faster than light. With one object at successive times there is no such protection. Experimenters have to show that their measurement is gentle.

- **Look where it is not.** Use a detector that reacts only to one of the two states, and keep the runs in which it did not react. For a macrorealist, the object was in the other state and nothing touched it.
- **Measure weakly.** A [[weak-measurement|weak measurement]] disturbs little and learns little. The average over many runs still gives the correlation.
- **Measure the clumsiness.** Prepare the states in question one by one and see how much the measurement changes each. A macrorealist must accept the result.

An experiment of the third kind was reported in 2016 with a superconducting ring in which a current of 170 nanoamperes flows in one direction or in both at once. The disturbance was far too small to explain the result. Many electrons take part in such a current, though how "macroscopic" this makes it is debated.

## Where it stands

Violations have been found in superconducting circuits, photons, nuclear spins and atoms. All agree with quantum mechanics. None involves anything one could see with the naked eye, so the question Leggett and Garg had in mind stays open at larger scales. Theories in which superpositions of large objects collapse by themselves are being tested in other ways.

## Where it leads

A measurement that can be repeated without changing its result is a [[quantum-nondemolition-measurement|nondemolition measurement]]. How the everyday world comes out of quantum mechanics is the subject of the [[classical-limit|classical limit]].

The chapter [Schrödinger's Cat and the Measurement Problem](/education/experiments/20-schrodinger-cat.html) of Quantum Experiments looks at large superpositions in the laboratory.
