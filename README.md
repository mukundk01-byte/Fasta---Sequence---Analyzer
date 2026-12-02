# FASTA Sequence Analyzer

A Python-based bioinformatics project that reads FASTA files and performs basic DNA and protein sequence analysis.

## About the Project

The FASTA Sequence Analyzer is a command-line tool developed using Python to analyze biological sequences in FASTA format.

The program allows users to specify whether the input sequence is DNA or protein and performs different sequence analyses based on the selected type.

This project was developed to apply Python programming concepts to basic bioinformatics problems.

## Features

### 1. FASTA File Handling
- Reads biological sequences from FASTA files.
- Removes whitespace and converts sequences to uppercase.
- Checks for empty sequences.
- Validates sequence characters.

### 2. DNA Sequence Analysis
- Calculates nucleotide frequency (A, T, G, C, N).
- Calculates nucleotide percentage frequency.
- Calculates GC content (%).
- Calculates AT content (%).
- Counts ambiguous nucleotides (N).
- Calculates total sequence length.

### 3. Protein Sequence Analysis
- Calculates amino acid frequency.
- Calculates amino acid percentage frequency.
- Identifies the most abundant amino acid.
- Identifies the least abundant amino acid.
- Calculates hydrophobic amino acid percentage.
- Calculates polar amino acid percentage.
- Calculates positively charged amino acid percentage.
- Calculates negatively charged amino acid percentage.

## Technologies Used

- Python 3
- File Handling
- Functions
- Conditional Statements
- Loops
- String Manipulation
- Sets and Generator Expressions

## How to Run

1. Clone or download this repository.
2. Make sure Python 3 is installed.
3. Open a terminal in the project directory.
4. Run the following command:

```bash
python fasta_analyzer.py
```

5. Enter the FASTA filename when prompted.
6. Specify the sequence type:
   - D for DNA
   - P for Protein

The program will display the corresponding sequence analysis results.

## Input Requirements

- Input must be in FASTA format.
- The current version supports one sequence per FASTA file.
- DNA alphabet: A, T, G, C, N.
- Protein alphabet: 20 standard amino acids.
- The user must specify the sequence type.

## Limitations

- Currently supports single-sequence FASTA analysis only.
- Does not support ambiguous amino acid codes such as X, B, Z and J.
- Sequence type must be specified manually.
- Does not preserve lowercase masking information.
- Protein physicochemical classifications use predefined amino acid groups.

## Future Improvements

- Support multiple FASTA sequences.
- DNA transcription and reverse complement.
- DNA-to-protein translation.
- Codon frequency analysis.
- Protein molecular weight calculation.
- Export analysis results to CSV.
- Integration with Biopython.

## Project Status

**Version 1.0 – Initial Release**

This project is under development. Additional features and improvements will be introduced in future versions.

## Author

Mukund Kulkarni

Developed as a learning project to explore Python programming and its applications in bioinformatics.

