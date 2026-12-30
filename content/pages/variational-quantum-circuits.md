## Can a quantum computer be tuned like an instrument?

To tune a guitar you do not calculate the tension of the string. You pluck it, listen, turn the peg a little and listen again. A variational quantum circuit is used in this way. It has gates with adjustable angles. The quantum computer plays, a classical computer listens and turns the pegs.

The attraction is that the circuit can be short. The famous algorithms need millions of gates, and present machines make an error about every few hundred to thousand. The price is that nothing promises success.

## The loop

Three things have to be chosen:

- **A circuit with angles.** It prepares a state \(\ket{\psi(\theta)}\) from \(\ket{0\dots0}\). Usually [[rotation-gates|rotations]] with the angles \(\theta_1, \theta_2, \dots\) alternate with fixed entangling gates such as the [[controlled-not-gate|controlled-NOT]]. Its layout is called the ansatz.
- **A cost.** This is the average of an observable, \(C(\theta) = \bra{\psi(\theta)}H\ket{\psi(\theta)}\). It should be small exactly when the task is solved.
- **An optimizer.** This is an ordinary program that proposes better angles.

If \(H\) is the energy of a molecule, the lowest cost is the ground-state energy. By the [[variational-principle|variational principle]] no state can have a lower average, so every result is an upper limit. This is the [[variational-quantum-eigensolver|variational quantum eigensolver]]. If \(H\) counts the violated conditions of a puzzle, one has the [[quantum-approximate-optimization-algorithm|quantum approximate optimization algorithm]]. If the cost compares outputs with labelled examples, it is [[quantum-machine-learning|machine learning]].

## Which way is down?

To improve the angles, one wants to know the slope. For the usual rotations it can be measured with the same circuit, run at two shifted angles:

\[
\begin{aligned}
\frac{\partial C}{\partial\theta} = \tfrac12\Big[&C\big(\theta + \tfrac\pi2\big) \\
&- C\big(\theta - \tfrac\pi2\big)\Big] .
\end{aligned}
\]

This is the [[parameter-shift-rule|parameter-shift rule]]. It is exact, although the two angles are far apart, because the cost is a pure sine wave in each angle.

## A worked example

Take one qubit, one rotation about \(y\), and the cost operator \(H = Z + \tfrac12X\). The state is \(\cos\frac\theta2\ket0 + \sin\frac\theta2\ket1\), and

\[
C(\theta) = \cos\theta + \tfrac12\sin\theta .
\]

- At \(\theta = 0\) the cost is 1. The rule gives the slope \(\tfrac12\big[\tfrac12 - (-\tfrac12)\big] = \tfrac12\), so \(\theta\) should be made smaller.
- Following the slope downhill leads to \(\theta = -153.4^\circ\), where the cost is \(-1.118\).
- The lowest eigenvalue of \(H\) is \(-\sqrt{1 + \tfrac14} = -1.118\). The circuit has found it.

Now count the measurements. Each run gives \(+1\) or \(-1\), and an average over \(N\) runs is uncertain by about \(1/\sqrt N\). To know the cost to 0.01 takes 10 000 runs, and to 0.001 a million. A molecule has thousands of terms instead of two, and hundreds of angles. The total can reach billions of runs, and this is often the true limit.

## The flat landscape

For small circuits the method works well. With growing size a problem appears that was described in 2018. In a circuit that can reach almost every state, the cost is nearly the same almost everywhere. The slopes shrink exponentially with the number of qubits. These are the [[barren-plateaus|barren plateaus]].

If the slope is of the order \(2^{-n/2}\), then for 50 qubits it is about \(3 \times 10^{-8}\). To see it above the noise of measurement would take some \(10^{15}\) runs. Noise in the gates flattens the landscape further.

One can avoid the plateaus by using circuits with a strong structure or a good starting point. But there is a catch. In many cases where a circuit provably has no plateau, the same structure also makes it possible to simulate it classically, at least once some data have been taken from a quantum device. How much room is left between the two is an open question.

## Choosing the circuit

An ansatz should contain a good solution and yet be easy to train, and these two wishes pull in opposite directions.

- A [[hardware-efficient-ansatz|hardware-efficient]] layout uses the gates that the machine does best. It is short, but knows nothing about the problem.
- A layout from the problem, such as [[unitary-coupled-cluster|unitary coupled cluster]] in chemistry, starts near the answer and respects its symmetries. It is much longer.
- A growing layout adds one gate at a time, whichever helps most. [[adapt-vqe|ADAPT-VQE]] works like this.

Even the classical part is hard in general: finding the best angles is [[variational-training-np-hard|NP-hard]] in the worst case. The same is true of training ordinary neural networks, which succeeds in practice nonetheless.

## What has been achieved

Small molecules and small puzzles have been treated on many machines, and the method is a good way to learn what the hardware can do. No useful problem has been solved in this way better than by classical computers. Whether that will change is disputed.

## Where it leads

Methods for reducing the errors without correcting them, such as [[zero-noise-extrapolation|zero-noise extrapolation]], were developed largely for these circuits. The same circuits can follow the motion of a system in time, in [[variational-quantum-simulation|variational simulation]].

The chapter [Variational Quantum Models](/education/qml/04-variational.html) of Quantum Machine Learning trains such circuits on data.
