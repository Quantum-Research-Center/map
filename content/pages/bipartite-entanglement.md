## When do two systems stop having states of their own?

Two dice in two closed boxes each show some number, whether or not anyone looks. The pair is described by describing each of them. The [[tensor-product|tensor product]] allows states of two quantum systems for which this fails: the pair has a definite state, and neither member does. Such pairs are called entangled.

## Pure states

A pure state of two systems \(A\) and \(B\) is a product if it can be written \(\ket a\ket b\). If not, it is entangled. For two qubits there is a quick test. Write

\[
\begin{aligned}
\ket\Psi = {}&c_{00}\ket{00} + c_{01}\ket{01} \\
&+ c_{10}\ket{10} + c_{11}\ket{11} .
\end{aligned}
\]

A product has \(c_{ij} = a_ib_j\), and then \(c_{00}c_{11} = a_0b_0a_1b_1 = c_{01}c_{10}\). The converse holds too. So the state is a product exactly when

\[
c_{00}c_{11} - c_{01}c_{10} = 0 .
\]

This is the determinant of the table of amplitudes. A determinant is zero only by coincidence, so nearly all states are entangled. Products are the exception.

For systems of any size the [[schmidt-decomposition|Schmidt decomposition]] does the same work. It writes the state as \(\sum_k\sqrt{\lambda_k}\,\ket{a_k}\ket{b_k}\) with orthonormal vectors on both sides. One term means a product, more than one means entanglement.

## How much?

Some states are only slightly entangled. The measure for pure states is the [[von-neumann-entropy|entropy]] of either half,

\[
E = -\sum_k\lambda_k\log_2\lambda_k ,
\]

which is 0 for a product and 1 for a [[bell-states|Bell state]] of two qubits. It has a practical meaning. From many copies of the state, two people who can act only on their own halves and talk by telephone can make \(E\) Bell pairs per copy, and they need as many to make the state.

Such local actions and messages can never create entanglement where there was none. That is what makes it a resource: it has to be produced by letting the systems interact, or by sending a quantum system from one place to the other.

## Mixed states

For mixed states correlation is not enough. If a referee tosses a coin and hands out \(\ket{00}\) or \(\ket{11}\), the two results always agree, and nothing quantum is involved. So a mixed state counts as entangled only if it is not a mixture of products:

\[
\rho \ne \sum_i p_i\,\rho_i^A \otimes \rho_i^B .
\]

States that can be written in this way are called separable. Finding out whether a given \(\rho\) can be is hard in general, because there are endless ways to split it. A simple test catches many cases. Transpose the part of \(B\) alone. A separable state stays a legal state, since each \(\rho_i^B\) does. If the result has a negative eigenvalue, the state is entangled. For two qubits the test never misses, which is the [[peres-horodecki-criterion|Peres–Horodecki criterion]].

## A worked example

**A pure state.** Take \(\ket\Psi = (\ket{00} + \ket{01} + \ket{10})/\sqrt3\). The determinant is \(0 - \tfrac13 = -\tfrac13\), so the state is entangled. The state of the first qubit is

\[
\begin{aligned}
\rho_A &= \tfrac13\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \\
\lambda_\pm &= \tfrac12 \pm \tfrac{\sqrt5}6 \approx 0.873,\ 0.127 ,
\end{aligned}
\]

and \(E \approx 0.550\). From a large number of copies one can obtain about 55 Bell pairs for every 100.

**A noisy state.** A source should make the Bell state \(\ket{\Phi^+}\), but with probability \(1 - p\) sends out complete noise:

\[
\rho = p\,\ketbra{\Phi^+}{\Phi^+} + (1 - p)\,\tfrac14 I .
\]

The transpose on one side turns the eigenvalues of \(\ketbra{\Phi^+}{\Phi^+}\) into \(\tfrac12, \tfrac12, \tfrac12, -\tfrac12\). The noise adds \((1-p)/4\) to each after scaling, so the smallest is

\[
\frac{1 - p}4 - \frac p2 = \frac{1 - 3p}4 .
\]

The state is entangled exactly when \(p > \tfrac13\). Up to two thirds of noise can be mixed in before the entanglement is gone.

A violation of the best known [[bell-inequalities|Bell inequality]], that of Clauser, Horne, Shimony and Holt, needs more: \(p > 1/\sqrt2 \approx 0.71\). Werner showed in 1989, with states of this kind, that some entangled states cannot violate any such inequality with ordinary measurements. Being entangled and being nonlocal are different things.

## What it is not

- **It is not a signal.** Whatever is done to \(A\), the state of \(B\) alone does not change. This is the [[no-signalling-principle|no-signalling principle]].
- **It is not a matter of distance.** Two properties of one atom can be entangled. Distance makes it surprising, not stronger.
- **It cannot be shared freely.** If \(A\) and \(B\) are in a pure entangled state, a third system cannot be correlated with them at all. This is the extreme case of the [[monogamy-of-entanglement|monogamy of entanglement]].

## Where it leads

Entanglement can be tested in the laboratory without measuring the whole state, by [[entanglement-witnesses|entanglement witnesses]]. With more than two systems there are several kinds that cannot be turned into each other, treated under [[multipartite-entanglement|multipartite entanglement]]. Entanglement of a system with its surroundings is what [[decoherence|decoherence]] is.

The [Composite Systems](/education/qubit-mechanics/08-composite.html) chapter of Qubit Mechanics gives practice with two qubits.
