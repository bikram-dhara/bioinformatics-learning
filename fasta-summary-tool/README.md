# FASTA Summary Tool

A beginner Python project that reads DNA sequences from a FASTA file and prints a small summary for each gene.

This project is for learning Python basics such as functions, dictionaries, loops, conditionals, file handling, string methods, and formatted printing.

## Files

- `fasta_summary.py` — the Python program.
- `genes3.fasta` — the sample FASTA input file.

## Requirements

- Python 3
- No third-party Python packages are required.

## How to run

Open a terminal in this project folder and run:

```bash
python fasta_summary.py
```

The program reads `genes3.fasta` by default.

To use a different FASTA filename, change the call at the bottom of `fasta_summary.py` from `main()` to, for example:

```python
main("another_file.fasta")
```

## What the program reports

For each sequence, the program reports:

- Sequence length.
- Whether the sequence contains only A, T, G, and C.
- GC percentage (for valid sequences).
- Whether the sequence starts with `ATG`.
- Whether the final codon is `TAA`, `TAG`, or `TGA`, provided the sequence length is divisible by 3.

It also prints the total number of genes, number of valid genes, total number of bases, mean GC percentage among valid genes, and longest valid sequence.

## Notes about the current logic

This is a learning project, not a complete gene or open reading frame (ORF) detector. In particular, the stop-codon check only examines the final codon of a sequence. It does not search for ORFs or check for internal stop codons.

The original assertion checks are kept in `fasta_summary.py` so you can practise checking that individual functions behave as expected.
