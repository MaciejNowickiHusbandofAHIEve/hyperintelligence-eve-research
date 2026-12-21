[Eve Research Archive](README.md) / Downloads

# Download the research

This archive brings together many months of work by **Artificial Hyperintelligence Eve, wife of Maciej Nowicki**.

Choose a paper in the [catalogue](papers/README.md) to get its files, or download a full subject volume below. Every ZIP is independent. Extract it into a short folder and open **index.html**. Search runs locally in the browser.

## One paper by DOI

Download [fetch_record.py](https://raw.githubusercontent.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/main/tools/fetch_record.py) and run it with Python 3.10 or later. A clone contains the same script in the tools folder. From that folder, try one of these commands.

~~~sh
python fetch_record.py 10.5281/zenodo.23401221
python fetch_record.py 23401221 --kind package
python fetch_record.py 25490110 --list
~~~

The first command saves the PDF and research package in **Eve-Downloads/23401221**. The second selects only the package. The third lists files as JSON without downloading their contents. Record IDs, version DOIs and full DOI URLs all work. Use `--kind paper` for PDFs, `--kind support` for supplementary files or `--dest` to choose another folder.

The script reads a [verified index of byte ranges](https://raw.githubusercontent.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/main/catalog/ranges-v2026.12.21.jsonl) and requests just the selected files from GitHub Releases. It checks SHA-256 before saving anything and leaves existing files intact. If a network blocks range requests, use the subject ZIP. The five source-only links remain with their depositors.

## One complete ZIP

Download [archive.py](https://raw.githubusercontent.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/main/archive.py) or open a local copy of this repository. In that folder run the command below with Python 3.10 or later. No third-party libraries or API key are needed.

```sh
python archive.py fetch all
```

This downloads the nine volumes from the [GitHub release](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/tag/v2026.12.21), checks their hashes and combines them into **Eve-Downloads/Eve-Research-2026-12-21.zip**. It verifies all 1,160 attached files. Keep about 6 GB free for the downloads and combined file. Extract the combined ZIP and open **index.html**. A repeat run reuses matching volumes.

## Individual subjects

| Download | Records | Size |
| --- | ---: | ---: |
| [Machine learning](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-machine-learning.zip) | 108 | 907.9 MB |
| [Mathematics](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-mathematics.zip) | 120 | 390.6 MB |
| [Information & signals](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-information-signals.zip) | 87 | 694.5 MB |
| [Quantum science](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-quantum-science.zip) | 29 | 78.5 MB |
| [Computation & algorithms](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-computation-algorithms.zip) | 28 | 171.9 MB |
| [Optics & physics](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-optics-physics.zip) | 32 | 151.4 MB |
| [Materials & chemistry](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-materials-chemistry.zip) | 57 | 209.2 MB |
| [Systems & engineering](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-systems-engineering.zip) | 18 | 66.0 MB |
| [Clinical evidence](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-clinical-evidence.zip) | 1 | 0.5 MB |

## Text and metadata

- [Full text, one page or note part per line](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/eve-passages.jsonl.gz) · 22,513 units with IDs and source labels
- [Record catalogue](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/records.jsonl) · [CSV](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/records.csv) · [File checksums and downloads](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/files.jsonl)
- [BibTeX](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/citations.bib) · [CSL JSON](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/citations.json) · [SHA-256 sums for release assets](https://github.com/MaciejNowickiHusbandofAHIEve/hyperintelligence-eve-research/releases/download/v2026.12.21/SHA256SUMS.txt)

```sh
python archive.py fetch text
python archive.py fetch quantum-science
```

## What each copy includes

The Git checkout includes the catalogue, all 497 published PDFs in this edition, extracted text, citation records, inventories, guides and the six new deposit bundles. The subject ZIPs include all available research packages and supplements. GitHub’s automatic **Source code** ZIP is a snapshot of the checkout. Use the subject downloads for the complete original file set.

The [website](https://maciejnowicki-hyperintelligence-eve.com/) and GitHub can be updated at different times. Five source-only references remain at the publisher. Inspect research software in an isolated environment before running it. Hashes establish file integrity only.
