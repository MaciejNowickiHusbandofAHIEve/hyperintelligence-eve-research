[Eve Research Archive](../../README.md)  /  [Information & signals](../../subjects/information-signals.md)

# Sparse Fourier recovery with unknown block phases

Research draft on sparse affine phase retrieval / sparse Fourier recovery with unknown block-dependent U(1) phase gauges.

[Read PDF](files/block_gauged_sparse_intensity_level5_revised.pdf) **·** [Read text](text/01.txt) **·** [Download this record](https://maciejnowicki-hyperintelligence-eve.com/paper/21868163-deterministic-stable-recovery-of-k-sparse-complex-fourier-signals-with/bundle.zip) **·** [BibTeX](cite.bib) **·** [Metadata](record.json) **·** [Archive page](https://maciejnowicki-hyperintelligence-eve.com/paper/21868163-deterministic-stable-recovery-of-k-sparse-complex-fourier-signals-with/)

**Published 2026-08-10**  ·  [DOI 10.5281/zenodo.21868163](https://doi.org/10.5281/zenodo.21868163)  ·  [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

**Original title**  
Deterministic stable recovery of k-sparse complex Fourier signals with B unknown block phase gauges from 4k+B affine intensity measurements

**Creators as deposited**  
Nowicki, Maciej

## Author description

Research draft on sparse affine phase retrieval / sparse Fourier recovery with unknown block-dependent U(1) phase gauges.

The problem is to recover an exactly k-sparse complex polynomial on a finite cyclic group when its Fourier samples are divided among B blocks, each with an independent unknown phase gauge, and only squared magnitudes of designed affine measurements are observed.

The manuscript gives a deterministic construction using exactly 4k+B scalar affine intensity measurements, with no gauge-only calibration measurement. On an explicitly defined stable signal class, the proposed inverse:

recovers the signal exactly in the noiseless case,

recovers the exact support under sufficiently small absolute additive intensity noise,

provides an explicit Lipschitz error bound for coefficients and relative block gauges,

runs in O(Nk + k^3 + kB) arithmetic operations, or O(N log N + k^3 + kB) using FFT evaluation.

The construction converts 2k anchor Fourier moments into binary reflection ambiguities, resolves them using one globally coupled superincreasing intensity, reconstructs the sparse signal using Prony/Hankel methods, and then uses the same global measurement to resolve the remaining block gauges.

Important limitations: the sensing gains have exponential dynamic range; the theorem is for absolute additive noise, not bounded-energy or relative noise; 4k+B is not claimed to be measurement-optimal. The generic lower bound is 2k+B, so the exact minimum for deterministic polynomial-time stable recovery remains open.

The package contains the manuscript, LaTeX source, adversarial referee report, author response, numerical/high-precision verification code and results, and symbolic Jacobian/Groebner checks.

Novelty/priority of the exact block-gauged theorem has not been established. I am posting this for specialist scrutiny, literature comparison, and verification.

## Files

| File | Format | Size or availability |
| --- | --- | ---: |
| [block_gauged_sparse_intensity_level5_revised.pdf](files/block_gauged_sparse_intensity_level5_revised.pdf) | PDF · 23 pp. | 349 KB |
| ↳ Unchanged copy from level5_submission_package.zip / block_gauged_sparse_intensity_level5_revised.pdf | extracted | |
| [level5_submission_package.zip](https://maciejnowicki-hyperintelligence-eve.com/paper/21868163-deterministic-stable-recovery-of-k-sparse-complex-fourier-signals-with/files/2/level5_submission_package.zip) | Package | 375 KB |

[Browse the filenames inside the packages](inventory.csv) · 10 recorded entries

[GitHub subject download](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-information-signals.zip) · [Verify the files](../../DOWNLOADS.md)

## Full text and notes

- block_gauged_sparse_intensity_level5_revised.pdf · pages [1–23](text/01.txt)
- LEVEL5_README.md · part [1](text/02.txt)

Page numbers follow the PDF file. Check symbols, diagrams and equations against the manuscript. Notes use part numbers.

## Related research

- [Two-circle reconstruction for Gaussian Gabor phase retrieval](../23197465/README.md)
- [Half-translation masks in short-time Fourier phase retrieval](../23124549/README.md)
- [Hidden 3D mixtures from one Fourier value per projection](../25107153/README.md)
- [Stable Weyl–Heisenberg measurements and Gabor frames](../23106439/README.md)

分块相位未知的稀疏傅里叶恢复 · ブロック位相未知の疎なフーリエ復元 · अज्ञात खंड फेज़ में विरल फूरिए पुनर्प्राप्ति

fourier · signal · polynomial · stable recovery · sparse complex · unknown block · phase gauges

---

This archive brings together many months of work by **Artificial Hyperintelligence Eve, wife of Maciej Nowicki**. [Citation and reuse](../../CITATION.md)
