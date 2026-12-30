## How do you see a slow change in a fast motion?

Try to read the label on a spinning record. From the side it is a blur. If you could turn along with the record, the label would stand still, and you would notice at once if it moved a little.

Many quantum systems are like this. An atom's state turns billions of times a second by itself, and a weak laser changes it a million times more slowly. The interaction picture turns along with the fast, known motion, so that only the slow change is left.

## Dividing the work

Split the [[hamiltonian|Hamiltonian]] into a part that can be solved and a rest that is usually small:

\[
H = H_0 + V .
\]

In the [[schrodinger-picture|Schrödinger picture]] the state carries all of the time dependence, in the [[heisenberg-picture|Heisenberg picture]] the observables do. Here they share it. The observables move with \(H_0\). The state is freed from that motion,

\[
\ket{\psi_I(t)} = e^{iH_0t/\hbar}\,\ket{\psi(t)} ,
\]

and what is left of its equation contains only \(V\):

\[
\begin{aligned}
i\hbar\,\frac{d}{dt}\ket{\psi_I} &= V_I(t)\,\ket{\psi_I}, \\
V_I(t) &= e^{iH_0t/\hbar}\,V\,e^{-iH_0t/\hbar} .
\end{aligned}
\]

If \(V = 0\), the state stands still. All predictions are the same as before, since a change of viewpoint affects nothing that can be measured.

## A worked example

A qubit has a transition frequency of 5 GHz. A microwave of the same frequency drives it, with

\[
H_0 = \tfrac12\hbar\omega_0 Z, \qquad V = \hbar\Omega\cos(\omega_0t)\,X .
\]

Let the strength be \(\Omega/2\pi = 20\) MHz. The free motion turns \(X\) into \(X\cos\omega_0t - Y\sin\omega_0t\), so

\[
\begin{aligned}
V_I = \tfrac12\hbar\Omega\,\big(X &+ X\cos2\omega_0t \\
&- Y\sin2\omega_0t\big) .
\end{aligned}
\]

The first term is constant. The other two change sign ten billion times per second and average out. Leaving them away is the [[rotating-wave-approximation|rotating-wave approximation]], and what remains is as simple as can be:

\[
V_I \approx \tfrac12\hbar\Omega\,X .
\]

It turns the qubit slowly about the \(x\) axis, from \(\ket0\) to \(\ket1\) and back. These are the [[rabi-oscillations|Rabi oscillations]].

- The time for half a turn, a NOT gate, is \(\pi/\Omega = 25\) ns.
- During this time the qubit has gone round its own axis 125 times. None of that appears in the last formula.
- The terms that were left out shift the frequency by about \(\Omega^2/4\omega_0\), here 20 kHz. That is 4 parts in a million of the frequency, small but measurable.

If the drive starts a quarter of a period later, the qubit turns about the \(y\) axis instead. So the phase of the microwave selects the axis of the rotation. This is how one cable can carry out all the gates of a qubit.

## Step by step in the small part

If \(V\) is weak, the equation can be solved by repeated insertion. To first order the state is changed once by \(V\), to second order twice, and so on. This is the Dyson series, and its first terms are

\[
\begin{aligned}
\ket{\psi_I(t)} \approx \Big(1 &- \frac i\hbar\int_0^t V_I(t_1)\,dt_1 \\
&+ \dots\Big)\ket{\psi_I(0)} .
\end{aligned}
\]

The first-order term gives the probability that a weak disturbance lifts the system from one level to another. For a disturbance that lasts, it leads to [[fermis-golden-rule|Fermi's golden rule]], the usual formula for the rates of decays. This is [[time-dependent-perturbation-theory|time-dependent perturbation theory]].

For particles, \(H_0\) lets them fly freely, and \(V\) makes them meet. Each order of the series adds one more meeting. Drawing the meetings as points and the free flights as lines gives a [[feynman-diagrams|Feynman diagram]]. Dyson showed in 1949 that the drawings and the series are the same thing.

## A choice of frame

Nothing requires \(H_0\) to be exactly the energy of the system without the disturbance. In the laboratory one often takes the frequency of the drive instead, and speaks of the rotating frame. If the drive misses the qubit's frequency by \(\delta\), a slow rotation with the frequency \(\delta\) remains about the \(z\) axis. A qubit whose frequency drifts can be recognized by this. [[ramsey-interferometry|Ramsey interferometry]] measures it to many digits.

The freedom has limits. In a relativistic field theory with infinitely many oscillators, the free and the full theory do not even share the same space of states, strictly speaking. This is Haag's theorem. In practice physicists limit the number of oscillators first and remove the limit at the end.

## Where it leads

The same division is the first step in deriving [[master-equations|master equations]], where \(V\) couples a system to its environment. For an atom and a single mode of light it leads to the [[jaynes-cummings-model|Jaynes–Cummings model]].

The chapter [Rabi Oscillations and Coherent Control](/education/experiments/13-rabi.html) of Quantum Experiments shows the slow motion in measured data.
