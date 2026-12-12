# FUNCTIONS

def nucl_frequency(seq):
    for base in "ATGCN":
        print(f"{base}: {seq.count(base)}")


def nucl_perc_freq(seq):
    for base in 'ATGCN':
        print(f"{base}: {(seq.count(base)/len(seq))*100:.2f}%")


def GC_perc(seq):
    return ((seq.count('G')+seq.count('C'))/len(seq))*100


def AT_perc(seq):
    return ((seq.count('A')+seq.count('T'))/len(seq))*100


def aa_frequency(seq):
    for aa in 'GAVLISTPDNQECMKRHFYW':
        print(f"{aa}: {seq.count(aa)}")


def aa_perc_freq(seq):
    for aa in 'GAVLISTPDNQECMKRHFYW':
        print(f"{aa}: {(seq.count(aa)/len(seq))*100:.2f}%")


def least_abundant_aa(seq):
    least = len(seq)

    for aa in 'GAVLISTPDNQECMKRHFYW':
        freq = seq.count(aa)

        if freq > 0 and freq < least:
            least = freq
            least_aa = aa

    return least_aa, least


def most_abundant_aa(seq):
    most = 0

    for aa in 'GAVLISTPDNQECMKRHFYW':
        freq = seq.count(aa)

        if freq > most:
            most = freq
            most_aa = aa

    return most_aa, most


def hydrophobic_perc(seq):
    hydrophobic = 'GAVLIMFWP'
    count = sum(seq.count(aa) for aa in hydrophobic)
    return (count / len(seq)) * 100


def polar_perc(seq):
    polar = 'STNQCY'
    count = sum(seq.count(aa) for aa in polar)
    return (count / len(seq)) * 100


def positive_perc(seq):
    positive = 'KRH'
    count = sum(seq.count(aa) for aa in positive)
    return (count / len(seq)) * 100


def negative_perc(seq):
    negative = 'DE'
    count = sum(seq.count(aa) for aa in negative)
    return (count / len(seq)) * 100


# FASTA FILE READING

filename = input('Enter FASTA filename with extension: ')

try:
    with open(filename, 'r') as f:
        lines = f.readlines()

except FileNotFoundError:
    print("1. Make sure your Python code and FASTA file are in the same folder.")
    print("2. Check whether you entered the filename correctly.")
    exit()


# READING MULTIPLE FASTA SEQUENCES

seq = {}
key = None

for line in lines:
    line = line.strip()

    if not line:
        continue

    if line.startswith('>'):
        key = line

        # Handling duplicate FASTA headers
        if key in seq:
            count = 2

            while f"{key} ({count})" in seq:
                count += 1

            key = f"{key} ({count})"

        seq[key] = ''

    else:
        if key is None:
            print("Error: Sequence found before FASTA header.")
            exit()

        seq[key] += ''.join(line.split()).upper()


# CHECKING FASTA FILE

if len(seq) == 0:
    print("Error: No sequence found in FASTA file.")
    exit()


# SEQUENCE TYPE DETECTION

dna_bases = set('ATGCN')
amino_acids = set('GAVLIPFYWSTCMNQDEKRH')


# ANALYSIS OF EACH SEQUENCE

for header, sequence in seq.items():

    print("\n" + "="*55)
    print("FASTA HEADER:", header)
    print("="*55)

    if len(sequence) == 0:
        print("Error: Empty sequence.")
        continue

    if set(sequence).issubset(dna_bases):
        seq_type = 'nucl'

    elif set(sequence).issubset(amino_acids):
        seq_type = 'protein'

    else:
        print("Error: Invalid sequence characters.")
        continue


    # FOR NUCLEOTIDE SEQUENCE

    if seq_type == 'nucl':

        print("\nSequence type: DNA")

        print("\nNumber of ambiguous bases:", sequence.count('N'))

        print('\nLength of sequence:', len(sequence), 'Nucleotides')

        print('\nNucleotide frequency:')
        nucl_frequency(sequence)

        print('\nNucleotide frequency in %:')
        nucl_perc_freq(sequence)

        print(f"\nGC percentage: {GC_perc(sequence):.2f}%")

        print(f"AT percentage: {AT_perc(sequence):.2f}%")


    # FOR PROTEIN SEQUENCE

    elif seq_type == 'protein':

        print("\nSequence type: Protein")

        print('\nLength of sequence:', len(sequence), 'Amino Acids')

        print('\nAmino Acid frequency:')
        aa_frequency(sequence)

        print('\nAmino Acid frequency in %:')
        aa_perc_freq(sequence)

        
        print('\nLeast abundant amino acid:', least_abundant_aa(sequence))

        print('Most abundant amino acid:', most_abundant_aa(sequence))

        print(f"\nHydrophobic amino acids: {hydrophobic_perc(sequence):.2f}%")

        print(f"Polar amino acids: {polar_perc(sequence):.2f}%")

        print(f"Positively charged amino acids: {positive_perc(sequence):.2f}%")

        print(f"Negatively charged amino acids: {negative_perc(sequence):.2f}%")

print("\nAnalysis completed!")
