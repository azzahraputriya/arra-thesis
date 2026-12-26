# Soil

The clay itself: where it comes from, what kind it is, and how samples are
prepared.

## Decisions

### D11 · Test one natural sandy clay, no manual mixing

- **Date:** 2026-12-20 · **Status:** decided (the supervisor's answer)
- **Keywords:** sandy clay, plasticity index, Atterberg limits, soil
- **What:** The test material is one natural soil, a *tanah lempung
  berpasir* (sandy clay), used as it is. No sand is mixed in by hand. PI
  comes from the Atterberg test and is not varied. This narrows D1.
- **Why:** The supervisor said the sample is 100% soil, with no mixing,
  and named it "lempung pasiran"; Arra confirmed sandy clay. The thesis
  uses "lempung berpasir". Not "pasir berlempung" (clayey sand): that
  is sand-dominant, a different soil. The Word example Arra was given
  uses "pasir berlempung" but describes it as sandy clay, which mixes the
  two up.
- **Considered:** Mixing clay with 0, 20 and 40% sand (D8). Dropped on the
  supervisor's word.
- **Revisit if:** the Atterberg test gives PI below 7, so the soil is not
  clay-like (F13, D14); or the supervisor renames the soil.

### D25 · The soil comes from in front of Arra's house

- **Date:** 2026-12-27 · **Status:** provisional, waiting for soil tests
- **Keywords:** soil, sandy clay, Atterberg limits, grain size
- **What:** The sample is natural soil dug in front of Arra's house.
- **Why:** Arra's answer on 2026-12-27.
- **Unverified:** that it is a sandy clay. The title depends on it, so test
  grain size and Atterberg limits first (F38).
- **Revisit if:** the tests give another soil name, or PI below 7.

### D28 · Vary grain size by sieving the same soil to two maximum sizes

- **Date:** 2026-12-27 · **Status:** provisional, waiting for the supervisor
- **Keywords:** grain size, sandy clay, plasticity index, soil
- **What:** The same natural soil is sieved to two maximum grain sizes:
  passing No. 10 (2 mm) and passing No. 40 (0,425 mm). Nothing is mixed in,
  so D11 holds. Grain size is measured on both.
- **Why:** Arra chose it on 2026-12-27 over dropping the variable. The
  Atterberg test uses soil passing No. 40, so both samples share one
  measured PI. The difference is the 0,425 to 2 mm part.
- **Risk:** a finer cut also raises the clay share. If little soil lies
  between the two sieves, the samples are nearly the same: check the
  gradation curve first.
- **Revisit if:** the supervisor names another way, or that part is small.

## Findings

### F19 · Garut sand is coarser than the Atterberg sieve

- **Keywords:** Atterberg limits, plasticity index, prior work
- The Atterberg test uses only soil that passes the 0.425 mm (#40) sieve
  (Q3). In S2's sieve analysis, only 8.4% of the Garut sand passes
  0.379 mm, and the fractions S2 tested (retained on #24 and #30) are all
  coarser than 0.59 mm. Sand like this would be sieved out, so a
  clay-sand mixture would test at the clay's own PI.
- **Source:** S2 Table III.1 (PDF p. 34).

### F38 · Liquefaction factors and the USCS name of a sandy clay, with pages

- **Keywords:** liquefaction, plasticity index, relative density, grain size, sandy clay, Atterberg limits
- Factors: relative density and confining stress (Boulanger and Idriss
  2004, p. 2-1); dense soils dilate and expel less water (Andrus 2003, p.
  19); PI < 7 sand-like, PI ≥ 7 clay-like (Boulanger and Idriss 2004, pp.
  2-12, 5-1); magnitude and cycles through the magnitude scaling factor
  (Andrus 2003, p. 13); age and cementation, with the Vs procedure limited
  to uncemented Holocene soils (Andrus 2003, pp. 2, 20). None of these
  sources names shaking frequency as a factor.
- Grain size: sieve above 0,075 mm and hydrometer below, plotted as a
  gradation curve; the hydrometer gives "only approximate results"
  (Samtani and Nowatzki 2006, pp. 2-9, 5-12, 5-15).
- USCS (Samtani and Nowatzki 2006, Table 4-9, pp. 4-15–4-16, after ASTM
  D2487): fine-grained if ≥ 50% passes No. 200; CL if LL < 50 and PI > 7 on
  or above the A-line, CH if LL ≥ 50 on or above it; ≥ 30% retained, mostly
  sand, adds "sandy"; 15–29% adds "with sand".
- If Arra's sandy clay has PI ≥ 7, Boulanger and Idriss call its failure
  cyclic failure, not liquefaction (see D14, D15).
- **Source:** the open PDFs of the three reports, read by the assistant on
  2026-12-22.

### F39 · Weight-volume relations, with pages

- **Keywords:** density, relative density, saturation, soil
- Samtani and Nowatzki 2006: porosity (Eq. 2-1) and void ratio (Eq. 2-2),
  p. 2-3; relative density for coarse-grained soil (Eq. 2-2a), pp. 2-3 to
  2-4; water content (Eq. 2-4), pp. 2-4 to 2-5; Gs of clays usually 2,5 to
  2,9, average 2,7, p. 2-7; dry and saturated unit weight, Table 2-2. The
  page numbers follow the footers in the text extracted from the PDF.
- The source writes unit weights. Bab II divides by g to get densities, and
  derives n = e/(1+e) from the two definitions.
- **Source:** Chapter 2 of the manual, read by the assistant on 2026-12-23
  from a copy on pdhonline.com (the FHWA site refused the download).

## Proposals

### P2 · Make plasticity the main variable

- **Keywords:** plasticity index, Atterberg limits, prior work
- Measure the Atterberg limits, then test clay mixed with 0/20/40% sand.
  S2's Garut sand serves as the 0% clay end, so the thesis reads as a
  sand-to-clay series.
- **Status:** chosen by D8, with sand content as the variable (F19).

### P5 · Control the clay's state by consolidation

- **Keywords:** consolidation, relative density
- Squeeze the clay under known loads instead of pouring and tapping it to a
  density. This gives a controlled, repeatable starting state (fixes the
  ad-hoc density scale in F7).

## Open questions

### Q10 · How is grain size varied?

- **Keywords:** grain size, sandy clay, soil
- With a natural soil that is not mixed (D11), how is grain size varied:
  sieving into fractions, or different batches? Bab I does not say yet.
  Ask the supervisor.
- **Status:** provisional answer in D28.

### Q2 · Clay source

- **Keywords:** soil
- Where does the clay come from, and how much is needed?
- **Status:** source answered by D25. The amount is still open.

### Q3 · Atterberg limits in-house?

- **Keywords:** Atterberg limits, rig
- Likely yes. The standard test (ASTM D4318) needs: a Casagrande cup with a
  grooving tool for the liquid limit (or a fall cone instead), a glass plate
  for rolling 3 mm threads for the plastic limit, a 0.425 mm (#40) sieve, a
  drying oven at about 110 °C, and a balance reading to 0.01 g. The oven and
  the cup are the parts to check for.
