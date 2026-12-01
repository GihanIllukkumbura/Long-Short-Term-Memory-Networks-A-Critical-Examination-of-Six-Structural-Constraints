# Search and screening protocol

This file records the search strategy used for the literature component of the manuscript. It is
deposited so that the review can be inspected and repeated. It is not a full PRISMA export: the
database result counts were not retained during searching, and no intermediate counts are
reconstructed here. The manuscript reports this omission as a limitation.

## Databases and window

| Database | Purpose |
| --- | --- |
| IEEE Xplore | Architecture, benchmark and systems literature |
| ACM Digital Library | Architecture and NLP literature |
| arXiv | Preprints and foundational technical reports |
| MDPI | Open-access sensor, time-series and industrial monitoring work |
| PubMed | Clinical time-series and physiological-signal work |

Publication window: January 2013 to January 2026, with backward chaining to recover foundational
pre-2013 papers (for example Hochreiter & Schmidhuber, 1997; Bengio et al., 1994).

## Boolean families

Five families were adapted to each database's syntax:

1. `("LSTM" OR "long short-term memory") AND (limitation OR bottleneck OR failure OR constraint)`
2. `"LSTM" AND ("long-range dependency" OR memory OR "copy memory" OR "adding problem" OR pMNIST)`
3. `"LSTM" AND (interpretability OR explainability OR adversarial OR robustness)`
4. `"LSTM" AND (Transformer OR TCN OR S4 OR Mamba OR xLSTM OR GRU OR NTM OR DNC)`
5. `("recurrent neural network" OR RNN) AND ("gradient instability" OR "hyperparameter sensitivity" OR metric)`

Database-specific syntax variants (field codes, truncation and proximity operators) were applied at
the time of searching but were not archived. The five families above are the recorded logic.

## Screening rules

Records were deduplicated by title, DOI/arXiv identifier and first-author/year match.

Title and abstract screening removed:

- hardware-only implementation papers;
- domain-specific applications without architectural analysis;
- papers in which LSTM appeared only as an unexamined baseline.

Full-text screening retained a paper only when a quantitative benchmark, a mechanism claim or an
architecture-level comparison could be extracted.

## Inclusion criteria

1. Peer-reviewed publication, or a preprint that is foundational, highly cited (≥ 50 citations at
   screening) or necessary to represent a current architecture family.
2. Publication between 2013 and January 2026, with backward-chained foundational exceptions.
3. Direct treatment of LSTM architectural properties or behaviour.
4. A quantitative benchmark, mechanism claim or architecture-level comparison that could be
   extracted.

## Exclusion criteria

- Hardware-only implementation papers.
- Domain-specific variants without architectural analysis.
- Papers using LSTM only as an unexamined baseline.
- Reviews used as primary evidence. Reviews were eligible only as tertiary context.

## Preprint rule

A preprint was eligible if it was foundational, had at least 50 citations at screening, or was
necessary to represent a current architecture family (for example RWKV-7). All preprints are
identified in the manuscript's reference list.

## Final corpus

The manuscript cites 47 references: 38 peer-reviewed or archival items and 9 preprints or technical
reports. PubMed and MDPI were searched for coverage of clinical and industrial time-series work;
neither supplied a primary benchmark value used in the manuscript's benchmark tables.

## Known limitation

Database export counts were not retained. The manuscript therefore reports a PRISMA-informed
workflow and a final corpus count rather than a reconstructed flow diagram with invented
intermediate numbers. Screening and coding were single-authored; no inter-rater reliability
statistic is available.
