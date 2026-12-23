# Loading

How the sample is shaken: frequency, amplitude, acceleration, number of
cycles, and whether water can drain.

## Findings

### F1 · S2's accelerations are computed from frequency, not measured

- **Keywords:** acceleration, amplitude, prior work
- S2's values match a = A(2πf)² with A = 0.05 m (the table's 5 cm amplitude)
  exactly: 1.5631 Hz → 4.82 m/s², 1.7585 Hz → 6.10 m/s²,
  1.9539 Hz → 7.54 m/s². So S2's conclusion that "higher frequency gives
  higher acceleration" holds by construction and says nothing about the soil.
- **Source:** S2 Tables IV.3 and IV.4.

### F2 · S1's accelerations are also computed from frequency

- **Keywords:** acceleration, amplitude, prior work
- 9 of 10 rows match a = A(2πf)² with A = 0.01 m (for example,
  3.0952 Hz → 3.7822 m/s²). Rows with the same frequency give the same
  acceleration to four digits. The first row (1.19048 Hz → 1.4323 m/s²) does
  not fit. Both theses mention an accelerometer, but the reported values
  behave like calculations. With amplitude fixed, frequency and acceleration
  cannot be separated in that rig.
- **Source:** S1 Table IV.3.

### F8 · S1 used shaking frequency to switch drainage on and off

- **Keywords:** drainage, prior work
- At 0.5 Hz the sand drained between cycles and compacted instead of
  liquefying. S1 puts this down to the small scale of the box.
  **Unverified:** clay lets water through thousands of times more slowly
  than sand, so it may stay undrained at every frequency the table can reach.
  If so, this switch does not carry over to clay.
- **Source:** S1 IV.2.

### F31 · The effect of frequency on resistance is not uniform

- **Keywords:** frequency, liquefaction, cyclic softening
- Nong (S9): clean Nakdong sand, cyclic direct simple shear, 0,05–1 Hz,
  Dr 40 and 80%. Resistance rises with frequency (Table 3; loose sand
  +9,6/12/15% from 0,05 to 1 Hz at 50/100/200 kPa; dense sand +19/11%
  from 0,05 to 0,5 Hz at 100/200 kPa). Reason given: plastic strain builds
  up faster at low frequency (p. 12). **Mismatch:** the abstract's
  percentages (15% and 19%, "0,1 to 0,5 or 1 Hz") do not fit Table 3, so
  Bab II quotes the table. The conclusion calls the tests "clean, dry"
  elsewhere "undrained", so Bab II does not say saturated.
- Dash (S11, abstract only): higher frequency gave faster pore pressure
  build-up and lower resistance. This is the opposite of Nong.
- Mortezaie 2012 (`Mortezaie2012`, Ch. 4): kaolinite, PI 28, simple shear,
  0,001–0,1 Hz. Degradation is larger at higher frequency (p. 60), rising
  20–50% per tenfold increase (p. 61), and pore pressure is higher at lower
  frequency (p. 59).
- All are element tests on sand or kaolinite, none on a shaker table.
- **Source:** S9, S11, `Mortezaie2012`.

### F40 · Peak acceleration of sinusoidal motion is A(2πf)²

- **Keywords:** acceleration, amplitude, frequency, shaker table
- a_max = Aω² (Eq. 15.8) with ω = 2πf. At fixed amplitude, doubling the
  frequency gives four times the acceleration. That the shaker table moves
  as a sine is an assumption, **unverified** on the rig.
- **Source:** `Moebs2016`, section 15.1, read online on 2026-12-23.

## Proposals

### P6 · Vary amplitude and frequency independently

- **Keywords:** amplitude, acceleration, cycles, shaker table
- Record the real accelerometer signal and count cycles, so acceleration is
  measured rather than computed (F1, F2).
