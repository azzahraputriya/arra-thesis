# Measurement

What we measure, how failure is detected, and how far the numbers can be
trusted.

## Decisions

### D13 · Measure Vp, the P-wave velocity

- **Date:** 2026-12-20 · **Status:** provisional, waiting for Q9
- **Keywords:** Vp, stiffness, saturation
- **What:** The wave is the P-wave. Vp is distance over travel time, read
  with the sonic viewer before shaking and between blocks of cycles. The
  stiffness ratio is (Vp/Vp₀)², from M = ρVp². Bab I, the title and the
  aims say Vp. Bab II still says Vs and must be rewritten.
- **Why:** Arra's choice: S1 and S2 used the S-wave, so the P-wave sets her
  thesis apart. The supervisor has not confirmed it, and gave no reason
  for P.
- **Considered:** Keeping Vs as in S1 and S2 (G = ρVs², F5, F22). It
  avoids the problem in F24. The rig as S1 and S2 describe it uses
  S-wave transmitters and receivers (F6). Whether it can also send P is
  **unverified**.
- **Revisit if:** the supervisor answers Q9 with "no", or the rig cannot
  send P-waves.

## Findings

### F3 · Both theses detect liquefaction by eye

- **Keywords:** liquefaction, prior work
- The onset of liquefaction is defined as the moment a 35 g screwdriver
  standing in the sand starts to sway. It is a yes/no visual call, not a
  measurement.
- **Source:** S1 III.3.3 step 5, S2 III.3.3 step 6.

### F4 · Neither thesis measured pore water pressure or saturation

- **Keywords:** pore water pressure, saturation, prior work
- Both list a pore pressure sensor as future work. Saturation is assumed when
  the water level reaches the sand surface. It is never checked.
- **Source:** S1 V.2 item 3, S2 V.2 item 3, S1 and S2 III.3.3.

### F5 · Vs was measured before and after shaking, not during

- **Keywords:** Vs, prior work
- In the undrained tests, S1 measures Vs right after liquefaction ("sesaat
  setelah likuefaksi") and S2 measures it before shaking. Only S1's drained
  test (0.5 Hz, 3 hours) takes Vs readings during shaking, every 15–30
  minutes.
- **Source:** S1 III.3.3, S2 III.3.3.

### F7 · Results reported without repeats or error bars

- **Keywords:** Vs, repeatability, relative density, prior work
- S1: Vs 276.9–339.15 m/s for saturated densities 1743–1898 kg/m³.
  S2: Vs 145.83–152.17 m/s (sieve #24) and 145.83–148.94 m/s (sieve #30).
  Each value comes from a single run. S2's two ranges overlap, so the
  grain-size effect may be within noise. S1's relative density treats the
  loosest and densest of its own 10 samples as 0% and 100%, instead of
  using standard minimum and maximum density tests.
- **Source:** S1 Table IV.1 and V.1, S2 V.1.

### F18 · Bender elements failed during strong shaking

- **Keywords:** Vs, shaker table, cycles, prior work
- In Ma et al.'s centrifuge tests, the shaking table's vibration made the
  bender elements fail during shaking. Vs could only be read once shaking
  stopped. S1 did read Vs during its slow drained test at 0.5 Hz (F5). So
  reading Vs between blocks of cycles, as P1 says, is the safer design.
  Reading it during shaking is a risk to test on the rig first.
- **Source:** `Ma2026`, PDF p. 4; F5.

### F20 · The clay degradation index assumes strain-controlled tests

- **Keywords:** stiffness, cycles, cyclic softening
- Idriss et al. define the degradation index δ = G_N/G_1 with
  t = −log δ / log N for tests that hold the cyclic strain fixed. A shaking
  table fixes the motion of the table, not the strain in the sample. So
  the thesis can report (Vs/Vs₀)² against N, but fitting t and comparing
  it with published values needs a caveat. The same source says that
  clays with higher PI degrade less.
- **Source:** `Mortezaie2012` p. 33 (Eq. 2.1–2.2) and p. 49, read in full
  by a helper agent; `Idriss1978`, abstract only.

### F22 · Vs between blocks measures a different stiffness than δ

- **Keywords:** Vs, stiffness, cycles
- Corrects F14. A Vs reading taken while the table is stopped gives the
  small-strain stiffness G_max after N cycles. Idriss et al.'s δ is a
  ratio of secant moduli at the cyclic strain, measured during loading.
  So (Vs/Vs₀)² is not the same ratio as δ. The two can only be compared
  in trend, not in value.
- **Source:** `Wair2012` p. 1 (G_max = ρVs² holds at strains of about
  10⁻³% or less); `Mortezaie2012` p. 33 (δ is a secant modulus ratio).
  Both read in full by a helper agent.

### F24 · In saturated soil, Vp follows the water

- **Keywords:** Vp, saturation, stiffness
- A P-wave also travels through water, so in a saturated sample Vp is set
  mostly by the pore water, not by the stiffness of the grain skeleton.
  Then M = ρVp² barely shows the loss of stiffness that the thesis wants
  to track. The S-wave does not pass through water, so Vs does not have
  this problem.
- **Source:** **unverified.** From general knowledge and search snippets
  (Vp is very sensitive to saturation). No source was read in full. To
  check in the literature pass.

## Proposals

### P1 · Track Vs during shaking

- **Keywords:** Vs, stiffness, cyclic softening, cycles
- Since G = ρVs², the ratio (Vs/Vs₀)² shows how much stiffness the clay has
  lost after each block of cycles. This replaces the screwdriver (F3, F5).
- **Status:** chosen by D8.

### P4 · Repeat each test

- **Keywords:** repeatability
- Run each condition at least 3 times and report error bars (F7).

## Open questions

### Q9 · Is the P-wave suitable for saturated soil?

- **Keywords:** Vp, saturation, stiffness
- Ask the supervisor: (a) given F24, does Vp show stiffness loss in
  saturated sandy clay? (b) Why P? Bab I gives no reason yet, and one
  sentence is waiting for the answer. (c) Can the rig send P-waves?
  (d) Is Vp still read between blocks of cycles, as Bab I now says?

### Q8 · Does pore pressure drain while Vs is read?

- **Keywords:** pore water pressure, drainage, Vs, cycles
- Vs is read in a pause between blocks of cycles. If pore water pressure
  drains during the pause, Vs recovers (F16), and the reading understates
  the loss of stiffness. This matters most for the 40% sand mixture. How
  long the pause lasts, and whether pore pressure can be logged (P3), is
  for Bab III.
