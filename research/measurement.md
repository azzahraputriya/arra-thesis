# Measurement

What we measure, how failure is detected, and how far the numbers can be
trusted.

## Decisions

### D13 · Measure Vp, the P-wave velocity

- **Date:** 2026-12-20 · **Status:** provisional, waiting for Q9 (the supervisor named the P-wave: D15)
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

### D18 · Bab II equations are assumed to be used in the results

- **Date:** 2026-12-21 · **Status:** replaced by D27
- **Keywords:** Vp, Vs, stiffness, plasticity index, cycles
- **What:** Until Bab III and Bab IV exist, Bab II keeps numbered equations
  for v = L/Δt, M = ρVp², (Vp,N/Vp0)², Gmax = ρVs², PI = LL − PL and
  δ = G_N/G_1. The two-phase Vp model (S5), σ' = σ − u and the parameter t
  stay in sentences without an equation number.
- **Why:** Arra's instruction on 2026-12-21: Bab II should use the equations
  the results will use, and she does not know yet which those are, so treat
  them as used. Only the first three follow from D13. Gmax needs Vs to be
  read (P7), PI needs Atterberg tests on the soil, and δ is compared only
  qualitatively with the stiffness ratio (F20, F22). **Unverified** that the
  results compute these.
- **Revisit if:** Bab III fixes what is measured and computed.

### D24 · Measure the P-wave only

- **Date:** 2026-12-27 · **Status:** decided (Arra's answer; not stated whether it is the supervisor's)
- **Keywords:** Vp, Vs, stiffness, saturation
- **What:** Only Vp is measured. P7 (read Vs too) is not taken up. Bab II
  keeps Vs as theory for comparison.
- **Why:** Arra's answer on 2026-12-27.
- **Risk:** by F26 and F29 Vp may barely move when the skeleton softens, and
  without Vs a flat result cannot be told apart from no softening. Bab III
  then needs a saturation check, repeats (P4) and a fine time reading (Q13).
- **Revisit if:** trial runs show no change in Vp, or the supervisor asks for Vs.

### D27 · Bab II keeps only equations the thesis will use

- **Date:** 2026-12-27 · **Status:** decided (replaces D18)
- **Keywords:** Vp, Vs, stiffness, density, acceleration, plasticity index
- **What:** The numbered equations for Gmax = ρVs² and δ = G_N/G_1 are
  removed; both ideas stay as sentences. The paragraph on picking S-wave
  arrivals (near-field effect, Yamashita 2009) is removed too. Eight
  numbered equations remain: M = ρVp², (Vp,N/Vp0)², v = L/Δt, porosity and
  void ratio, dry density, saturated density, a_max and PI.
- **Why:** Only Vp is measured (D24), and δ needs strain-controlled tests
  (F20, F22). Arra approved it on 2026-12-27.
- **Considered:** adding S13's equations (stress, strain, Hooke, Young's
  modulus). Rejected: this thesis does not compute them. σ' = σ − u stays
  in a sentence.
- **Revisit if:** Bab III drops one of the eight, or Vs is measured.

### D30 · Compute M only when the sample height changes

- **Date:** 2026-12-29 · **Status:** decided
- **Keywords:** Vp, stiffness, density, saturation
- **What:** The stiffness ratio comes from Vp alone when the sample height
  stays the same. M = ρVp² is computed only when the height changes, with
  void ratio, porosity and saturated density worked out again. Initial M is
  not reported in a table. All eight equations of D27 stay.
- **Why:** Arra's choice on 2026-12-29. The planned results are Vp0 and the
  stiffness ratio, so M is needed only when the density changes.
- **Considered:** a table of initial M per condition, which would show
  differences in starting stiffness that the ratio hides. Not chosen.
- **Revisit if:** the supervisor asks for stiffness values, not only ratios.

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
- **Status:** checked in F26 (the water part) and F29 (the open part).

### F26 · In saturated soil, Vp follows the water (F24 checked)

- **Keywords:** Vp, saturation, stiffness
- Vp rises steeply with saturation: about 500 m/s at B = 0 to about
  1.700 m/s at B = 0,95 in Toyoura sand, while Vs stays at 216 m/s. Water
  alone is 1.492 m/s at 20 °C, and fully saturated soil is only 10–15%
  faster than water (S4, p. 382). Full saturation needs B > 0,97 and
  Vp > 1.480 m/s together; Vp was 1.512–1.570 m/s at B 0,97–0,98 (S6,
  p. 6, Table 4). "The P-wave propagation is controlled by the fluid
  instead of the contacts in the granular medium" (S7, p. 676). The
  skeleton matters below about Sr = 95% (S5, p. 788).
- **Status:** F24 is now verified for the part about water. It is not
  verified for the part that matters most: whether Vp still shows skeleton
  softening (F29).
- **Source:** S4, S5, S6, S7, read in full.

### F27 · A first-arrival Vp can be wrong in partly saturated soil

- **Keywords:** Vp, saturation
- In S5's bender element tests, picking the first arrival in the time
  domain gave Vp 1.400–1.500 m/s at B ≈ 0,70. S5 calls this "not
  realistic": the first wave front travels through the water. A
  frequency-domain correction gave 545–632 m/s (pp. 782–784). S5 also
  rejected cross-correlation (p. 778).
- **Source:** S5, read in full. Sand with bender elements, not our rig.

### F28 · S2's rig records the P-wave first arrival

- **Keywords:** Vp, Vs, saturation, prior work
- S2's draft says the receiver signal has the P-wave first and then the
  S-wave. It picks the P arrival time (tp) on the oscilloscope as the first
  consistent change in amplitude (Bab IV.2), in dry, saturated and
  shaken conditions. It reports Vs only, and no Vp values. So the rig's
  receiver sees the P arrival. A clean Vp in saturated sandy clay is not
  shown, and we do not know whether the transmitter is tuned for P.
- **Status:** partly answers Q9(c): the P arrival is recorded.
  **Unverified:** whether Vp from it is reliable (F27).
- **Source:** S2, Bab III.3.1 and IV.1–IV.2, read in the draft PDF Arra
  shared on 2026-12-21.

### F29 · Inference: the skeleton adds only about 2% to a saturated Vp²

- **Keywords:** Vp, saturation, stiffness
- **Inference, not a source claim.** S5's Eq. 5 with B = 1/(1+nKb/Kf) is the
  Gassmann form: ρVp² = 4G/3 + Kb + Kf/n. With S5's values (n = 0,41,
  G0 = 29,4 MPa, Kb,0 = 82 MPa) and Kf = ρwVw² ≈ 2,23 GPa, the fluid term
  Kf/n is about 5,4 GPa and the skeleton terms 0,12 GPa, about 2% of the
  total. The same numbers give Vp ≈ 1.680 m/s, close to the 1.700 m/s of
  S4. If the skeleton lost half its stiffness, Vp² would fall by about
  1% and Vp by about 0,5% (about 9 m/s). Small-strain values and
  ρs = 2.650 kg/m³ are assumed. The thesis's own soil will differ.
- **Why it matters:** the ratio (Vp/Vp₀)² would barely move when the
  skeleton softens, but would move with saturation or gas. No source read
  tested Vp after the skeleton softened (S4 measured Vp only at the start
  of the cyclic tests, p. 384). Bab II says this in subbab 2.3.
- **Source:** S5 Eq. 5 and Tables 4–5, S4 p. 382. Arithmetic is ours.

### F37 · In saturated soil, Vp follows porosity, and only by a few percent

- **Keywords:** Vp, saturation, density, grain size
- Zimmer et al. 2007 (*Geophysics* 72(1), E15–E25, doi
  10.1190/1.2364849), read in full from the authors' copy: clean sands and
  glass beads, porosity 0,26–0,44 set by grain-size mixing and compaction.
  Water-saturated Vp, computed by Gassmann substitution from dry
  measurements, "demonstrate a consistent increase with decreasing
  porosity" (abstract, p. E15); the low- to high-porosity difference is
  "300 m/s (15%)" (p. E19, Fig. 4); the trend fits the Reuss average of
  water and quartz (p. E21).
- Hamilton and Bachman 1982 (*JASA* 72(6), 1891–1904, doi
  10.1121/1.388539), abstract only (paywalled): in saturated marine
  sediments "compressibility of pore water is the critical factor", and
  average velocity can be predicted from mean grain size or porosity
  "within 1% or 2%".
- Not used: Foti et al. 2002 and Emerson and Foray 2006 (abstracts or
  metadata only).
- An AI estimate with Wood's equation, not from any source: about 3%
  change in Vp per 0,05 change in porosity near porosity 0,40–0,45. The
  sonic viewer's resolution has to be checked against changes this size.
- **Source:** searches by the assistant on 2026-12-22.

### F41 · Travel times read to 0,01 ms are too coarse for a saturated Vp

- **Keywords:** Vp, saturation, repeatability, prior work
- S2's Table IV.1 fits Vs = L/ts with L = 7 cm, the box's short side:
  0,48 ms gives 145,83 m/s and 0,47 ms gives 148,94 m/s. All its arrival
  times are listed to 0,01 ms, so its Vs values differ by single reading
  steps. (In Table IV.2 some rows are off by one step.)
- The P arrival is listed as 0,11 to 0,12 ms. Over 7 cm that is about 580
  to 640 m/s, far below water (1.492 m/s, F26). The table does not say if
  the sample was dry or saturated, or if a system delay is included.
- **Our arithmetic:** at Vp = 1.500 m/s the travel time is 47 us over 7 cm,
  133 us over 20 cm and 200 us over 30 cm. One 0,01 ms step then changes
  Vp by about 21%, 7,5% and 5%. The expected effects are a few percent
  (F37) or less (F29). A 1% change in Vp over 7 cm is about 0,5 us.
- **Unverified:** whether 0,01 ms is the instrument's limit or only how S2
  rounded. Check on the oscilloscope before Bab III fixes the method.
- **Source:** S2 Tables IV.1 and IV.2 and III.3.1, read on 2026-12-23.

### F42 · S13 reports a lower Vp at liquefaction

- **Keywords:** Vp, liquefaction, grain size, prior work
- Arrival time and Vp, with Vp = 7 cm / tp (7 cm is back-calculated; the
  text does not state it):

  | Sample | Dry | Initial (wetted) | Liquefied | After shaking |
  |---|---|---|---|---|
  | Sieve <24 | 50 us, 1.400 | 51 us, 1.372,55 | 53 us, 1.320,75 | 51 us, 1.372,55 |
  | Sieve 24 | 40 us, 1.750 | 41 us, 1.707,32 | 43 us, 1.627,91 | 41 us, 1.707,32 |
  | Remixed | 45 us, 1.555,56 | 50 us, 1.400 | 53 us, 1.320,75 | 51 us, 1.372,55 |

  Vp in m/s. For sieve <24 the table prints 2.320,75 (liquefied) and
  1.320,75 (after); the values above are recomputed from the printed tp.
- S13 reads this as Vp falling when pore pressure rises and partly
  recovering afterwards, and says signal amplitude falls too.
- **Our arithmetic:** (Vp/Vp₀)² from initial to liquefied is 0,93, 0,91 and
  0,89.
- **Source:** S13 Tables IV.1 and IV.II (pp. 30, 33), Fig. IV.3 (p. 32).

### F43 · S13's Vp values do not yet show that Vp tracks stiffness

- **Keywords:** Vp, saturation, density, pore water pressure, repeatability
- The drop is only 2–3 us, and tp is listed in whole us. One step is about
  2% of Vp and 4% of Vp². No repeats or error bars are given.
- Dry sand is faster than wetted sand in all three samples. S4 found the
  opposite: about 500 m/s at B = 0 and 1.700 m/s near saturation (F26).
  The wetted and liquefied values of sieve <24 and the remixed sample are
  also below water alone (1.492 m/s).
- In Fig. IV.3 the signal already swings strongly from about 10–20 us,
  before the listed tp of 45–53 us, so tp is not the first visible
  deviation. No zero-distance delay or acrylic wall correction is
  described. The dry and initial curves overlap although their listed tp
  differ by 5 us.
- Density is the same dry and wetted (2,04; 1,91; 1,84 g/cm³), though water
  adds mass. Dry sand at 2,04 would need a porosity of about 0,23 (grains
  2,65 g/cm³ assumed). Saturation is judged by eye.
- The two grain sizes also differ in density, so their effects on Vp cannot
  be separated.
- Pore pressure is 78,4 Pa, from an 8 mm water rise in a hose. **Our
  arithmetic:** that equals the effective stress under only about 0,8–0,9 cm
  of submerged sand, so it does not show zero effective stress in the whole
  sample.
- **Inference:** by F29 the skeleton is about 2% of a saturated Vp², so
  losing all of it could not give a 7–11% drop. Gas bubbles, the arrival
  pick or the reading step are other possible causes.
- **Use:** cite S13 as prior work and for what it reports, not as proof
  that (Vp/Vp₀)² measures stiffness.
- **Source:** S13 pp. 30–34; F26, F29.

## Proposals

### P1 · Track Vs during shaking

- **Keywords:** Vs, stiffness, cyclic softening, cycles
- Since G = ρVs², the ratio (Vs/Vs₀)² shows how much stiffness the clay has
  lost after each block of cycles. This replaces the screwdriver (F3, F5).
- **Status:** chosen by D8.

### P4 · Repeat each test

- **Keywords:** repeatability
- Run each condition at least 3 times and report error bars (F7).

### P7 · Read Vs next to Vp

- **Keywords:** Vp, Vs, saturation, stiffness
- Vs ignores the pore water (F26) and the rig already records the S arrival
  (S1, S2, F28). Reading both would let Vs carry the stiffness and Vp carry
  the saturation, which is how the sources use them. Bab II already holds
  Vs as the comparison (D16).
- **Status:** not chosen (D24).

## Open questions

### Q9 · Is the P-wave suitable for saturated soil?

- **Keywords:** Vp, saturation, stiffness
- Ask the supervisor: (a) given F24, does Vp show stiffness loss in
  saturated sandy clay? (b) Why P? Bab I gives no reason yet, and one
  sentence is waiting for the answer. (c) Can the rig send P-waves?
  (d) Is Vp still read between blocks of cycles, as Bab I now says?
- **Status:** partly answered by F26 and F28. The rest moved to Q11.

### Q8 · Does pore pressure drain while Vs is read?

- **Keywords:** pore water pressure, drainage, Vs, cycles
- Vs is read in a pause between blocks of cycles. If pore water pressure
  drains during the pause, Vs recovers (F16), and the reading understates
  the loss of stiffness. This matters most for the 40% sand mixture. How
  long the pause lasts, and whether pore pressure can be logged (P3), is
  for Bab III.

### Q11 · Does Vp show stiffness loss in a saturated sample?

- **Keywords:** Vp, Vs, saturation, stiffness
- Take F26 and F29 to the supervisor: (a) in a saturated sample Vp is set
  by the water and the skeleton adds about 2% (inference). Does the thesis
  keep (Vp/Vp₀)² as the stiffness ratio, add Vs as well (P7), or use Vp
  as a saturation check? (b) May Bab II cite S2 for the basics of P and S
  waves, or must it stand alone? Bab II is written with S2 cited (D16).
- **Status:** open. Arra takes it to the supervisor. It carries the part
  of Q9 that F26 did not settle.
- **Update 2026-12-26:** S13 reports exactly this drop in sand (F42), but
  its data do not settle the question (F43).

### Q13 · What time resolution and wave path does the rig allow?

- **Keywords:** Vp, repeatability
- Can the arrival be read to 0,1–0,5 us, and can the transducers sit on the
  20 or 30 cm sides instead of the 7 cm side (F41)? What is the delay at
  zero distance?
- **Status:** open, to check in the lab.
- **Update 2026-12-26:** S13 lists tp in whole us on what looks like the same
  7 cm path (F42), so 0,01 ms is probably S2's rounding, not the limit. S13's
  P arrivals (40–53 us) also disagree with S2's (110–120 us, F41). Ask Fitri
  or the lab for the raw signals, the sampling interval and the delay.
- **Update 2026-12-28:** renumbered from Q12, which writing.md already used.
  Commits adcdc76 and 037aff3 call this question Q12.
