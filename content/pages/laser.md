## What is special about laser light?

A lamp of 60 W lights a room. A laser of 60 W cuts steel. The difference is not the energy but its order. The lamp spreads its photons over countless directions and colours, with about one or fewer in each mode of the field. The laser puts nearly all of them into one.

Matter has to be persuaded to do this. The idea came from Einstein in 1917, and the first working device from Theodore Maiman in 1960.

## Three things light does to an atom

Take two levels of an atom and light whose photons carry just the energy between them. Einstein found that three things happen.

- **Absorption.** An atom below takes a photon and goes up.
- **Spontaneous emission.** An atom above falls after a while and sends a photon in a random direction.
- **Stimulated emission.** An atom above, met by a photon, falls at once and gives off a second photon with the same colour, direction and phase.

Absorption and stimulated emission are equally strong. Whether a beam grows or fades depends only on which atoms are more numerous:

\[
\text{gain} \;\propto\; N_{\rm up} - N_{\rm down} .
\]

The copying is not a quantum cloning machine. [[spontaneous-emission|Spontaneous emission]] always adds some random photons, as the [[no-cloning-theorem|no-cloning theorem]] demands.

## Turning the numbers upside down

In a body at rest the lower level is always fuller. At room temperature and for red light, the share of atoms above is about \(10^{-33}\). Heating brings the two closer but never past equality.

So a laser needs a detour. Atoms are lifted to a third level, from which they drop quickly to the upper laser level, where they stay for a long time. They pile up there until more are above than below. This is called population inversion. The energy can come from a lamp, an electric current or another laser.

The second part is a pair of mirrors. Light runs back and forth between them and is amplified on each pass, and one mirror lets a small part out as the beam. Only waves that fit between the mirrors survive.

## The threshold

As long as the gain is smaller than the loss at the mirrors, the device is a poor lamp. When the gain passes the loss, the light builds up suddenly and in one mode. It stops growing when it empties the upper level as fast as the pump fills it.

Below the threshold the field has no fixed phase. Above it the field settles on one, though nothing prefers one phase to another. The change resembles a [[landau-theory-of-phase-transitions|phase transition]], as when a magnet picks a direction. The number of photons follows the Poisson distribution, and the light is close to a [[coherent-states|coherent state]].

## A worked example

A small red laser gives 1 mW at 633 nm. Its mirrors are 30 cm apart, and the output mirror lets 1 % through.

- One round trip takes 2 ns, and one photon in a hundred leaves each time. So a photon stays for about 200 ns.
- The beam carries \(3.2 \times 10^{15}\) photons a second. The light inside must then hold \(3.2 \times 10^{15} \times 200\) ns, or \(6 \times 10^8\) photons, all in one mode.
- A glowing body at 6000 K, as hot as the surface of the Sun, has 0.02 photons in a mode of this colour.

The laser beats the Sun by a factor of nearly 30 billion in each mode, with a thousandth of a watt.

How pure is the colour? Now and then a spontaneous photon joins the beam with a random phase, and gives the total a tiny push. With many photons a single push counts for little. The width that remains is the [[schawlow-townes-linewidth|Schawlow–Townes limit]],

\[
\Delta\nu \approx \frac{\pi h\nu\,(\Delta\nu_c)^2}{P} .
\]

Here \(\Delta\nu_c = 1/(2\pi \times 200\ \text{ns}) \approx 0.8\) MHz is the width of the empty cavity. The result is less than a thousandth of a hertz, on a light frequency of \(4.7 \times 10^{14}\) Hz. Real lasers are much broader, because their mirrors shake.

## Why physicists cannot do without it

A steady light wave of one colour is a tool for handling single atoms. It drives an atom from one level to another in a controlled way, which is a [[coherent-control|gate on a qubit]]. It pushes on atoms, and [[laser-cooling|laser cooling]] uses this to slow them to a crawl. It holds them in place in [[optical-tweezers|optical tweezers]]. Locked to a cavity, it serves as the pendulum of [[atomic-clocks|atomic clocks]].

Because its phase stays steady for so long, laser light is also the light of choice for [[optical-interferometry|interferometers]]. It is not a source of single photons, though. Weakening it only makes more of the pulses empty.

## Where it leads

A laser that gives very short, regular pulses contains many evenly spaced colours at once, an [[optical-frequency-combs|optical frequency comb]], which counts the vibrations of light. Two lasers can make an opaque gas transparent, which is [[electromagnetically-induced-transparency|electromagnetically induced transparency]].

The chapter [Trapped Ions](/education/hardware/09-trapped-ions.html) of Quantum Hardware shows a computer in which lasers do almost all the work.
