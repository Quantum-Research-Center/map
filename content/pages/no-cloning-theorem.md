## Why is there no copy button for quantum states?

A file can be copied without end, and the copies are as good as the original. If quantum states could be copied, much of quantum theory would fall apart. One could copy a single particle a million times, measure the copies, and read off its state, although one measurement of one particle never reveals it. The no-cloning theorem says that no such machine exists. Its proof needs nothing but the linearity of quantum mechanics.

## The machine that cannot be built

A copying machine takes a system in an unknown state \(\ket\psi\) and a blank system in a fixed state \(\ket0\), and should produce

\[
\ket\psi\ket0 \mapsto \ket\psi\ket\psi
\]

for every \(\ket\psi\). Suppose that it works for \(\ket0\) and \(\ket1\):

\[
\ket0\ket0 \mapsto \ket0\ket0, \qquad \ket1\ket0 \mapsto \ket1\ket1 .
\]

This much is possible, and a [[controlled-not-gate|CNOT gate]] does it. Now feed in the [[superposition|superposition]] \(\alpha\ket0 + \beta\ket1\). The machine is linear, so its output is already decided:

\[
\alpha\ket{00} + \beta\ket{11} .
\]

A true pair of copies would be

\[
\alpha^2\ket{00} + \alpha\beta\ket{01} + \alpha\beta\ket{10} + \beta^2\ket{11} .
\]

The two agree only if \(\alpha\beta = 0\). A machine that copies the basis states therefore fails for every superposition of them. What it makes instead is an entangled pair.

## Which states can be copied together?

A second proof shows exactly where the line runs. The machine may contain anything else it needs, in a starting state \(\ket m\), and the whole evolves by a [[unitary-operators|unitary]]. If it copies both \(\ket\psi\) and \(\ket\phi\),

\[
\begin{aligned}
\ket\psi\ket0\ket m &\mapsto \ket\psi\ket\psi\ket{m_\psi}, \\
\ket\phi\ket0\ket m &\mapsto \ket\phi\ket\phi\ket{m_\phi} .
\end{aligned}
\]

A unitary keeps inner products, so

\[
\braket{\phi}{\psi} = \braket{\phi}{\psi}^2\, \braket{m_\phi}{m_\psi} .
\]

Either \(\braket{\phi}{\psi} = 0\), or it can be cancelled and \(1 = \braket{\phi}{\psi}\braket{m_\phi}{m_\psi}\). Neither factor is larger than 1 in absolute value, so in the second case \(|\braket{\phi}{\psi}| = 1\) and the two states are the same.

So a machine can copy two different states only if they are orthogonal. Orthogonal states can be told apart with certainty, and copying them is copying a classical label. This is how ordinary files can be copied although the world is quantum mechanical.

## What the theorem does not forbid

- **Preparing a known state many times.** Whoever knows the recipe can follow it again. The theorem is about a state that is given and not known.
- **Moving a state.** [[quantum-teleportation|Teleportation]] makes the state appear elsewhere, and the original is destroyed on the way.
- **Copying badly.** A machine can make two imperfect copies of any qubit, each passing a test against the original with probability \(\tfrac56\). Bužek and Hillery found it in 1996, and no machine that treats all states alike does better.

## A worked example

Feed the CNOT gate with \(\ket\psi = \tfrac35\ket0 + \tfrac45\ket1\) and a blank \(\ket0\). It returns

\[
\tfrac35\ket{00} + \tfrac45\ket{11} .
\]

Test the pair against two true copies, \(\ket\psi\ket\psi\), which are

\[
\tfrac1{25}\big(9\ket{00} + 12\ket{01} + 12\ket{10} + 16\ket{11}\big) .
\]

The inner product is

\[
\tfrac1{125}\big(27 + 64\big) = \tfrac{91}{125} = 0.728,
\]

so the pair passes with probability \(0.728^2 \approx 0.530\).

Test one of the two alone. On its own, each is in the state \(\ket0\) with probability \(\tfrac9{25}\) and \(\ket1\) with probability \(\tfrac{16}{25}\), so it passes with probability \(\big(\tfrac9{25}\big)^2 + \big(\tfrac{16}{25}\big)^2 = \tfrac{337}{625} \approx 0.539\). That is little better than a coin toss, and well below the \(0.833\) of the best machine. The original has been spoiled as well: it is now one half of the pair, and does no better than the copy.

For \(\ket0\) or \(\ket1\) the same gate would have scored 1.

## What would go wrong otherwise

Alice and Bob share the [[bell-states|Bell state]] \((\ket{00} + \ket{11})/\sqrt2\). Alice measures her qubit in the basis \(\ket0, \ket1\) or in the basis \(\ket\pm\), and Bob's qubit is then in one of the two states of the basis she chose. One measurement cannot tell him which basis that was. A thousand copies could: measured in the basis \(\ket0, \ket1\), they would all agree in the first case and be mixed in the second. Alice's choice would reach him at once, however far away he was. A proposal of this kind, by Nick Herbert, prompted the proofs of Wootters and Zurek and of Dieks in 1982.

## Where it leads

The theorem limits, and it protects. An eavesdropper cannot keep a copy of a signal and send on the original, which is one root of [[quantum-key-distribution|quantum key distribution]]. A quantum computer cannot guard its data by keeping spares, so [[quantum-error-correction|quantum error correction]] has to spread the information over many qubits instead, and a weak signal in a fibre cannot be amplified, so long links need [[quantum-repeaters|quantum repeaters]].

For mixed states the corresponding statement is the [[no-broadcasting-theorem|no-broadcasting theorem]]: only states whose density operators commute can be shared out in this way.

The [No-Cloning & Quantum Teleportation](/education/programming/07-no-cloning-teleportation.html#section-7-2) chapter of Quantum Programming runs the failed copy in code.
