## How do you write down a quantum computation?

A quantum computation on \(n\) qubits is a [[unitary-operators|unitary]] matrix with \(2^n\) rows and columns, followed by a measurement. For 50 qubits nobody can write that matrix down, and no laboratory can carry it out in one stroke. What a laboratory can do is act on one or two qubits at a time. A quantum circuit describes the large unitary as a sequence of such small steps, in a form that a person can read and a machine can follow.

## Reading a circuit

A circuit is a drawing with three ingredients.

- **Wires** run from left to right, one for each [[qubits|qubit]]. A wire is a qubit in time, not a cable in space.
- **Gates** are boxes on one or more wires. Each is a small unitary acting on those qubits only.
- **Measurements** end a wire, or turn it into a classical bit that may control later gates.

Usually every qubit starts in \(\ket0\). A gate \(G\) on one wire leaves the others alone, so on the whole system it is the [[tensor-product|tensor product]] of \(G\) with identities. Gates on different wires commute, and may be drawn one above the other and carried out at once.

One convention causes many mistakes. A circuit is read from left to right, but a product of operators acts from right to left. The circuit with \(A\) first and \(B\) second is the operator \(BA\).

## A small set of gates is enough

Which gates should be allowed? The answer matters less than one might fear. All one-qubit gates together with the [[controlled-not-gate|CNOT gate]], which flips one qubit when another is \(\ket1\), produce every unitary on \(n\) qubits exactly. A finite set, such as the Hadamard gate, the \(T\) gate and CNOT, approximates every unitary as closely as desired. The [[solovay-kitaev-theorem|Solovay–Kitaev theorem]] adds that the price for higher precision is small, so changing from one universal set to another changes the length of a computation only a little.

Universal does not mean cheap. A general unitary on \(n\) qubits has \(4^n\) real parameters, while each gate brings in at most a fixed number of them. Most unitaries therefore need a number of gates that grows exponentially with \(n\). The useful ones are the exceptions, and finding them is what the design of quantum algorithms is about.

## Size and depth

The cost of a circuit is counted in two ways.

- **Size** is the number of gates. Every gate can fail, so size decides how much error builds up.
- **Depth** is the number of layers, where gates on different qubits share a layer. Depth decides how long the computation takes, and so how long the qubits must survive.

A problem counts as efficiently solvable if circuits whose size grows as a polynomial in the length of the input solve it with high probability. One more condition is needed: an ordinary computer must be able to produce the circuit for each length quickly. Without it, the answers to a hard problem could be hidden in the choice of circuit. The problems solvable in this way form the class [[bqp|BQP]].

## A worked example

The task is to prepare, from \(\ket{0000}\), the state \((\ket{0000} + \ket{1111})/\sqrt2\).

A Hadamard gate on qubit 1 gives \((\ket{0000} + \ket{1000})/\sqrt2\). A CNOT from qubit 1 to qubit 2 gives \((\ket{0000} + \ket{1100})/\sqrt2\). Two more, from 2 to 3 and from 3 to 4, finish the job. The size is 4 and, since each gate waits for the one before it, the depth is 4.

After the second step qubits 1 and 2 both carry the value to be copied, so both can work. Apply the CNOT from 1 to 3 and the CNOT from 2 to 4 in the same layer. The size is still 4, but the depth is 3.

For \(n\) qubits, the chain has depth \(n\). The second method doubles the number of finished qubits in each layer, and has depth \(1 + \log_2 n\) when \(n\) is a power of two. For 1024 qubits that is 11 layers instead of 1024.

Can the depth stay fixed as \(n\) grows? With gates on two qubits, one layer lets a qubit influence at most 2 qubits, and \(d\) layers at most \(2^d\). Looking back from the end, an output qubit depends on at most \(2^d\) inputs, and these reach at most \(2^d \cdot 2^d = 4^d\) outputs. All \(n\) outputs are correlated with the first one, and two outputs that share no input are uncorrelated. So \(4^d \ge n\), and the depth has to grow at least as \(\tfrac12\log_2 n\).

That bound assumes that measurements come only at the end. With measurements partway through, and gates that depend on their results, a fixed depth is enough. Such circuits are called [[dynamic-circuits|dynamic circuits]].

## What the drawing leaves out

The model assumes that gates are exact and that any two qubits can interact. On a real device gates err, and often only neighbours interact, so a circuit has to be [[programming-and-compilation|compiled]] into one the device can run. If the error per gate is below a threshold, [[quantum-error-correction|error correction]] can carry out long circuits reliably, at the cost of many more qubits.

The circuit is also not the only model. A computation can be driven by measurements on an entangled state, or by slowly changing a Hamiltonian. Each of these can imitate circuits efficiently and be imitated by them, so the circuit model loses nothing in what can be computed efficiently.

## Where it leads

Circuits are the language of nearly everything in quantum computing: [[phase-estimation|phase estimation]], [[grovers-algorithm|Grover's search]] and [[syndrome-measurement|syndrome measurement]] are all stated as circuits. Asking which circuits an ordinary computer can follow leads to [[classical-simulation|classical simulation]].

The [Multi-Qubit Circuits & Composition](/education/programming/06-circuits.html) chapter of Quantum Programming builds and runs them in code.
