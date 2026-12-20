# Prior work

Earlier theses and published studies this thesis builds on.

## Sources

### S1 · Linda Sopianti (2025), Ottawa sand

- **Keywords:** liquefaction, Vs
- Ni Komang Linda Sopianti (10221023), *Pendugaan Potensi Likuefaksi Tanah
  Menggunakan Analisis Gelombang S Melalui Eksperimen Laboratorium dengan
  Medium Pasir Ottawa*, Tugas Akhir draft, Sarjana Fisika ITB, 2025.
  Supervisor: Gunawan Handayani.

### S2 · Tsabita Priatna (2026), Garut sand

- **Keywords:** liquefaction, Vs
- Tsabita Kinanti Najwa Priatna (10222073), *Estimasi Potensi Likuefaksi
  Tanah Berbasis Pengukuran Kecepatan Gelombang S pada Eksperimen
  Laboratorium Menggunakan Medium Pasir Garut*, Tugas Akhir draft, Sarjana
  Fisika ITB, 2026. Supervisor: Gunawan Handayani.

### S3 · Upomo et al. (2023), Petobo flowslide

- **Keywords:** liquefaction
- Togani Cahyadi Upomo, Muhsiung Chang, Rini Kusumawardani, Galih Ady
  Prayitno, Chih-Ping Kuo and Untoro Nugroho, "Assessment of Petobo
  Flowslide Induced by Soil Liquefaction during 2018 Palu-Donggala
  Indonesian Earthquake", *Sustainability* 15(6), 5371, 2023, DOI
  10.3390/su15065371. Key `Upomo2023`. Open access under CC BY
  (Crossref license link: creativecommons.org/licenses/by/4.0).

The S1 and S2 PDFs are kept out of this repo on purpose. They are
unpublished, and their usage page says copying needs the author's
permission. Section and table numbers in this folder refer to those drafts.

## Findings

### F13 · Plasticity index 7 separates sand-like from clay-like soil

- **Keywords:** plasticity index, Atterberg limits, liquefaction, cyclic softening
- Boulanger & Idriss keep "liquefaction" for sand-like soils and use
  "cyclic failure" for the matching behaviour of clay-like soils. They call
  a fine-grained soil clay-like at PI ≥ 7 and sand-like at PI < 7. The real
  change is gradual, over PI of about 3 to 8. LL and PI should come from the
  Casagrande cup (Q3).
- This checks the claim D2 marked **unverified**. One difference in wording:
  the 2004 report says "cyclic failure". "Cyclic softening" as the term is
  from the abstract of the 2006 paper only (Q5).
- **Source:** `Boulanger2004` p. 1-1 (terms) and p. 2-12 (PI ≥ 7, 3 to
  8, Casagrande cup). Read in full. `Boulanger2006`: abstract only.

### F14 · More plastic soils lose less stiffness under cycles

- **Status:** corrected by F22 (the last sentence).
- **Keywords:** plasticity index, stiffness, cycles, cyclic softening
- Vucetic & Dobry: soils with higher PI stay closer to linear at small
  strain and degrade less at larger strain. Idriss et al. describe clay
  stiffness after N cycles with a "degradation index", the current
  stiffness as a fraction of the first, fitted to tests on San Francisco Bay
  Mud. This is the same ratio P1 would read from (Vs/Vs₀)².
- **Source:** `Vucetic1991` and `Idriss1978`, abstracts only. The
  exact form of the index against N is still to be read in the original.

### F15 · Sand-clay series have been tested, but without Vs

- **Keywords:** plasticity index, cycles, liquefaction, Vs
- Sun et al. test clay with 0, 25, 50 and 75% sand in cyclic direct simple
  shear. More sand makes effective stress drop and strain grow faster. Gu et
  al. shake sand with 0, 10 and 20% clay fines in a centrifuge. Resistance
  to liquefaction rises from 0 to 10% fines and falls from 10 to 20%.
  Neither abstract mentions Vs.
- **Source:** `Sun2024` and `Gu2022`, abstracts only.

### F16 · Vs during shaking has been tracked, but only in sand

- **Keywords:** Vs, pore water pressure, liquefaction, shaker table
- Lee et al. track Vs with bender elements in centrifuge shaking tests. Vs
  drops as pore water pressure rises and recovers as it drains away. Ma et
  al. do the same on silty sand. Strong shaking cut Vs from 206 to 78 m/s
  (63%), and it then recovered to its starting value.
- **Source:** `Lee2012`, abstract only. `Ma2026`, read in full,
  PDF p. 4.

### F17 · First literature pass on Q6: no match found

- **Keywords:** Vs, cyclic softening, plasticity index, cycles
- Searched the open web on 2026-12-03 for: Vs or bender elements during
  cyclic loading on sand-clay mixtures with PI as a variable, shaking table
  tests on clay with Vs during shaking, and Vs between cycles in cyclic
  triaxial tests on clay. No study found that tracks Vs under cyclic
  loading across a sand-to-clay series.
- The closest work covers each half alone: the series without Vs (F15),
  and Vs during shaking in sand only (F16). So what P1 and P2 together
  would add is the combination.
- This is a web search, not a database search. It does not prove the study
  has never been done.
- **Source:** the searches above, with F15 and F16.

### F21 · Clay keeps part of its effective stress under cycles

- **Keywords:** pore water pressure, liquefaction, cyclic softening
- In Boulanger & Idriss's examples, sand reaches r_u = 100% (zero effective
  stress, "initial liquefaction"). Cloverdale clay levels off near
  r_u = 80%, keeping about 20% of its effective stress. A pore pressure
  sensor (P3) would show this difference directly.
- **Source:** `Boulanger2004` p. 2-3 and p. 2-6, read in full by a helper
  agent.

### F23 · Palu-Donggala 2018 facts used in Bab I

- **Keywords:** liquefaction
- Magnitude Mw 7,5 on 28 September 2018. Four flowslides: Balaroa, Petobo,
  Jono Oge and Sibalaya Selatan. Thousands dead or missing, with no exact
  number (BNPB, as the paper reports it). The Petobo flow moved more than
  800 m and covered about 1,64 km². Figure 1 of the paper (map of the four
  areas) is used as Gambar 1 in Bab I. **Unverified:** the paper's page
  did not show whether this map is the authors' own or adapted from
  another source, and the caption credits the paper.
- **Source:** S3, read from the open-access page.

### F25 · No source found for Vp in shaking tests of sandy clay

- **Keywords:** Vp, sandy clay, prior work
- A web search during the Bab I rewrite found nothing on Vp measured
  during cyclic shaking of sandy clay or clayey sand. It was not a
  Scopus or Google Scholar search (see Q6), so Bab I makes no "no one has
  done this" claim. Bab I's sentence on Sun et al. and Gu et al. rests on
  abstracts only (F15): how their samples were made is **unverified**.

## Open questions

### Q6 · Has the sand-to-clay idea been done?

- **Keywords:** Vs, cyclic softening, plasticity index
- Has a lab study already measured Vs during cyclic loading across a
  sand-to-clay series? To check in the literature pass.
- **Status:** partly answered by F17. Still to do: the same search in
  Scopus or Google Scholar through the ITB library.
