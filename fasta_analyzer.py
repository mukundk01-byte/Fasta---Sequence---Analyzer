
# Functions

def nucl_frequency(seq):
    for base in "ATGCN":
        print(f"{base}:{seq.count(base)}")


def nucl_perc_freq(seq):
    for base in "ATGCN":
        print(f"{base}:{(seq.count(base)/len(seq))*100:.2f}%")


def GC_perc(seq):
    return ((seq.count('G')+seq.count('C'))/len(seq))*100


def AT_perc(seq):
    return ((seq.count('A')+seq.count('T'))/len(seq))*100


def aa_frequency(seq):
    for aa in 'GAVLISTPDNQECMKRHFYW':
        print(f"{aa}:{seq.count(aa)}")


def aa_perc_freq(seq):
    for aa in 'GAVLISTPDNQECMKRHFYW':
        print(f"{aa}:{(seq.count(aa)/len(seq))*100:.2f}%")


def least_abundant_aa(seq):
    least=len(seq)
    least_aa=None

    for aa in 'GAVLISTPDNQECMKRHFYW':
        freq=seq.count(aa)
        if freq>0 and freq<least:
            least=freq
            least_aa=aa

    return least_aa, least


def most_abundant_aa(seq):
    most=0
    most_aa=None

    for aa in 'GAVLISTPDNQECMKRHFYW':
        freq=seq.count(aa)
        if freq>most:
            most=freq
            most_aa=aa

    return most_aa, most


def hydrophobic_perc(seq):
    hydrophobic='GAVLIMFWP'
    count = sum(seq.count(aa) for aa in hydrophobic)
    return (count/len(seq))*100


def polar_perc(seq):
    polar='STNQCY'
    count=sum(seq.count(aa) for aa in polar)
    return (count/len(seq))*100


def positive_perc(seq):
    positive='KRH'
    count=sum(seq.count(aa) for aa in positive)
    return (count/len(seq))*100


def negative_perc(seq):
    negative='DE'
    count=sum(seq.count(aa) for aa in negative)
    return (count/len(seq))*100


# FASTA file reading

filename = input('Enter Fasta filename with .fasta extension: ')

try:
    with open(filename, 'r') as f:
        file = f.readlines()

except FileNotFoundError:
    print("1. Make sure your Python code and FASTA file are in the same folder.")
    print("2. Make sure you have entered the FASTA filename correctly.")
    exit()

seq=''

for lines in file:
    if not lines.startswith('>'):
        seq+=lines.strip()

seq=seq.upper()

# Checking for empty sequence

if len(seq)==0:
    print("Error: No sequence found in FASTA file.")
    exit()


# Sequence identification

choice=input("Is your sequence DNA or Protein? Enter D/P: ").upper()

if choice =='D':
    if all(char in 'ATGCN' for char in seq):
        file = 'nucl'
    else:
        print("Error: Invalid DNA sequence characters.")
        exit()

elif choice=='P':
    if all(char in 'GAVLIPFYWSTCMNQDEKRH' for char in seq):
        file = 'protein'
    else:
        print("Error: Invalid protein sequence characters.")
        exit()

else:
    print("Error: Please enter D for DNA and P for Protein.")
    exit()


# For nucleotide sequence

if file=='nucl':

    print("\nSequence type: DNA")

    print("\nNumber of ambiguous bases is:", seq.count('N'))

    print('\nLength of sequence is:', len(seq), 'Nucleotides')

    print('\nNucleotide frequency is:')
    nucl_frequency(seq)

    print('\nNucleotide frequency in % is:')
    nucl_perc_freq(seq)

    print(f"\nGC percentage is: {GC_perc(seq):.2f}%")

    print(f"AT percentage is: {AT_perc(seq):.2f}%")


# For protein sequence

elif file=='protein':

    print("\nSequence type: Protein")

    print('\nLength of sequence is:', len(seq), 'Amino Acids')

    print('\nAmino Acid frequency is:')
    aa_frequency(seq)

    print('\nAmino Acid frequency in % is:')
    aa_perc_freq(seq)

    print('\nLeast abundant amino acid is:', least_abundant_aa(seq))

    print('Most abundant amino acid is:', most_abundant_aa(seq))

    print(f"\nHydrophobic amino acids: {hydrophobic_perc(seq):.2f}%")

    print(f"Polar amino acids: {polar_perc(seq):.2f}%")

    print(f"Positively charged amino acids: {positive_perc(seq):.2f}%")

    print(f"Negatively charged amino acids: {negative_perc(seq):.2f}%")
