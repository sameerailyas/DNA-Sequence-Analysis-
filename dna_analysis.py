# dna_analysis.py
sequences = [
    "ATGCGTACGTAGCTAGCTAGCTA",
    "ATTTGCGGCCGTAATCG",
    "GGGCCCATAATGCCGTTAG"
]

def gc_content(seq):
    gc = seq.count("G") + seq.count("C")
    return round(gc / len(seq) * 100, 2)

def reverse_complement(seq):
    complement = {'A':'T', 'T':'A', 'C':'G', 'G':'C'}
    return ''.join(complement.get(base, 'N') for base in seq[::-1])

if __name__ == "__main__":
    print("{:<5} {:<25} {:<6} {:<10} {}".format("No.", "Sequence", "Length", "GC%", "Rev-Complement"))
    for i, seq in enumerate(sequences, start=1):
        print("{:<5} {:<25} {:<6} {:<10} {}".format(i, seq, len(seq), gc_content(seq), reverse_complement(seq)))
