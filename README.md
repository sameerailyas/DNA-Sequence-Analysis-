# DNA-Sequence-Analysis-
# DNA Sequence Analysis

## Overview

A beginner Python project for basic DNA sequence analysis. The script takes a list of DNA sequences and calculates two standard properties for each: GC content and reverse complement.

## What It Does

For each input sequence, the script computes:

- **Length** — total number of bases in the sequence
- **GC content (%)** — the percentage of the sequence made up of guanine (G) and cytosine (C) bases, a commonly used metric in sequence analysis and molecular biology
- **Reverse complement** — the complementary DNA strand, read in reverse (A pairs with T, C pairs with G), which is the sequence that would appear on the opposite strand of the DNA double helix

Results are printed in a formatted table for easy comparison across sequences.

## Example Output

Running the script on the three sample sequences produces a table showing each sequence's length, GC percentage, and reverse complement side by side.

## Tech Stack

- Python (standard library only, no external dependencies)

## Files

- `dna_analysis.py` — main script containing the GC content and reverse complement functions

## Notes

This project focuses on core string-processing logic used throughout bioinformatics workflows. GC content is used in applications ranging from primer design to genome annotation, and reverse complement calculation is fundamental to working with double-stranded DNA data.
