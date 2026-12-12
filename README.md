# Mini Bioinformatics Toolkit 🧬

A Python-based bioinformatics project designed to analyse DNA and protein sequences from FASTA files.

This project reads FASTA files containing multiple biological sequences, identifies sequence types, and performs basic nucleotide and amino acid composition analysis.

It was developed as a practical application of Python programming concepts in bioinformatics.

---

## Features

### 1. FASTA File Handling
- Reads biological sequences from FASTA files.
- Supports multiple sequences in a single file.
- Handles duplicate FASTA headers.
- Removes unnecessary whitespace and converts sequences to uppercase.
- Detects sequences appearing before a FASTA header.

### 2. DNA Sequence Analysis
- Identifies DNA sequences.
- Calculates nucleotide frequency (A, T, G, C, N).
- Calculates nucleotide percentage composition.
- Calculates GC content (%).
- Calculates AT content (%).
- Counts ambiguous nucleotide bases (N).

### 3. Protein Sequence Analysis
- Identifies protein sequences.
- Calculates the frequency of all 20 standard amino acids.
- Calculates amino acid percentage composition.
- Identifies the most abundant amino acid.
- Identifies the least abundant amino acid.
- Calculates hydrophobic amino acid percentage.
- Calculates polar amino acid percentage.
- Calculates positively charged amino acid percentage.
- Calculates negatively charged amino acid percentage.

### 4. Error Handling
- Handles missing FASTA files.
- Detects empty sequences.
- Detects sequences with invalid characters.
- Handles duplicate sequence headers.

---

## Technologies Used

- **Programming Language:** Python 3
- **Concepts:** Functions, loops, dictionaries, sets, conditional statements and string manipulation.
- **File Handling:** Reading FASTA files using Python file handling.

No external Python libraries are required.

---

## Project Structure

```text
mini-bioinformatics-toolkit/
│
├── main.py
│
├── sample_data/
│   ├── MultiFasta.txt
│   ├── DNA.fasta
│   └── Protein.fasta
│
├── README.md
│
└── .gitignore
```

---

## How to Run

### Step 1: Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/mini-bioinformatics-toolkit.git
```

### Step 2: Navigate to the project directory

```bash
cd mini-bioinformatics-toolkit
```

### Step 3: Run the Python program

```bash
python main.py
```

### Step 4: Enter the FASTA filename

When prompted, enter the FASTA filename, including its extension.

Example:

```text
Enter FASTA filename with extension: sample_data/MultiFasta.txt
```

The program will analyse each sequence and display its results in the terminal.

---

## Example FASTA Input

```text
>DNA_Sequence_1
ATGCGATCGATCGATCGATC

>Protein_Sequence_1
MKWVTFISLLFLFSSAYS
```

The program analyses each sequence separately and displays the corresponding nucleotide or protein composition statistics.

---

## Sequence Identification

The program identifies sequences using their character composition.

- DNA: A, T, G, C, N
- Protein: 20 standard amino acid one-letter codes.

**Note:** Character-based sequence identification has limitations. A protein sequence containing only DNA-compatible characters may be classified as DNA. RNA and non-standard amino acid symbols are not currently supported.

---

## Limitations

- Currently supports DNA and standard protein sequences only.
- Does not currently support RNA sequences.
- Does not support non-standard amino acid symbols such as X.
- Sequence-type identification is based on character composition.
- Protein property classifications use simplified amino acid groups.

---

## Future Improvements

- RNA sequence identification and analysis.
- DNA to RNA transcription.
- Reverse complement generation.
- DNA to protein translation.
- Protein molecular weight calculation.
- Exporting analysis results to CSV or TXT files.
- Improved sequence validation and classification.

---

## Learning Objectives

The main objective of this project was to apply Python programming concepts to biological sequence analysis.

Through this project, I practised:

- Python functions and modular programming.
- Dictionary-based storage of multiple biological sequences.
- String manipulation and sequence processing.
- File handling and exception handling.
- Basic biological sequence analysis.
- Applying programming logic to real bioinformatics problems.

---

**Project:** Mini Bioinformatics Toolkit  
**Language:** Python  
**Domain:** Bioinformatics / Computational Biology

**Version:** 1.0
