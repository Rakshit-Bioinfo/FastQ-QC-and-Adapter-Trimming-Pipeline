# FastQ QC and Adapter Trimming Pipeline

![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white)
![Environment](https://img.shields.io/badge/Environment-Linux%20%2F%20WSL%20Ubuntu-orange?logo=ubuntu&logoColor=white)
![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library%20Only-brightgreen)
![Domain](https://img.shields.io/badge/Domain-Bioinformatics-purple)

A lightweight, pure-Python bioinformatics pipeline built from scratch to preprocess raw single-end FASTQ sequencing data. It implements the core preprocessing workflow of standard tools like `Trimmomatic` and `fastp` without external dependencies.

---

## Biological Context

Raw sequencing reads contain low-confidence base calls (which introduce false positives in variant calling and downstream analysis) and residual sequencing adapters (which interfere with alignment and genome assembly). This pipeline applies three sequential filtering steps:

1. **Quality Control (QC):** Filters out reads with low Phred quality scores.
2. **Adapter Trimming:** Detects and removes artificial adapter sequences from each read.
3. **Length Filtering:** Discards post-trimming reads shorter than 30 bp.

---

## Pipeline Features

* **Zero External Dependencies:** Written entirely in standard Python 3 without Biopython or third-party packages.
* **Memory-Efficient Streaming:** Uses `while` loops and guard clauses (`continue`) to stream reads record-by-record in constant memory rather than loading the entire FASTQ file into RAM.
* **Synchronized Sequence & Quality Trimming:** Keeps nucleotide sequences and Phred quality strings strictly aligned in length after adapter removal.
* **Dual-Format Output:** Exports cleaned reads as both **FASTQ** (for alignment tools) and **FASTA** (for sequence analysis).
* **Automated Reporting:** Writes a summary report tracking total processed reads, filtering losses, and final retention.

---

## Repository Structure

```text
FastQ-QC-and-Adapter-Trimming-Pipeline/
├── data/
│   └── sea_lion.fastq                    # Raw single-end FASTQ input (ENA: SRR020192)
├── scripts/
│   └── fastq_cleaner.py                  # Core QC, adapter trimming, and conversion script
├── results/
│   ├── clean_reads.fastq                 # High-quality, trimmed FASTQ output
│   ├── clean_reads.fasta                 # Converted FASTA output
│   └── pipeline_summary_report.txt       # Automated data-loss and retention report
└── README.md                             # Project documentation
```

---

## Getting Started

### Prerequisites

* Python 3.x
* Linux / WSL (Ubuntu) or any standard terminal environment

### Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/Rakshit-Bioinfo/FastQ-QC-and-Adapter-Trimming-Pipeline.git
   cd FastQ-QC-and-Adapter-Trimming-Pipeline
   ```

2. **Run the pipeline:**
   ```bash
   python3 scripts/fastq_cleaner.py
   ```

3. **View the summary report:**
   ```bash
   cat results/pipeline_summary_report.txt
   ```

---

## Results Summary (`SRR020192`)

Tested on a real-world sequencing dataset from the ENA Sequence Read Archive (Accession: `SRR020192`).

| Metric | Read Count | % of Raw Reads |
| :--- | :---: | :---: |
| **Total Raw Reads Processed** | 41,892 | 100.00% |
| **Reads Discarded (Bad Quality)** | 23,959 | 57.19% |
| **Reads Discarded (Too Short, < 30 bp)** | 9,880 | 23.58% |
| **Reads with Adapters Trimmed** | 9,880 | 23.58% |
| **High-Quality Reads Saved** | **8,053** | **19.22%** |

### Sample Report Output (`results/pipeline_summary_report.txt`)

```text
---FASTQ QC & ADAPTER TRIMMING REPORT---
Total Processed Reads: 41892
Reads discarded(Bad quality): 23959
Reads discarded(Too short): 9880
Reads that had Adapters Trimmed: 9880
Total high quality reads saved: 8053
```

---

## Author

**Rakshit Sinha**  
B.Sc. Bioinformatics | Chhatrapati Shivaji Maharaj University, Navi Mumbai  
GitHub: [@Rakshit-Bioinfo](https://github.com/Rakshit-Bioinfo)