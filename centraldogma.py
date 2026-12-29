# DNA to RNA to Protein
# Standard genetic code table
codon_table = {
    "UUU": "F", "UUC": "F", "UUA": "L", "UUG": "L",
    "CUU": "L", "CUC": "L", "CUA": "L", "CUG": "L",
    "AUU": "I", "AUC": "I", "AUA": "I", "AUG": "M",
    "GUU": "V", "GUC": "V", "GUA": "V", "GUG": "V",
    "UCU": "S", "UCC": "S", "UCA": "S", "UCG": "S",
    "CCU": "P", "CCC": "P", "CCA": "P", "CCG": "P",
    "ACU": "T", "ACC": "T", "ACA": "T", "ACG": "T",
    "GCU": "A", "GCC": "A", "GCA": "A", "GCG": "A",
    "UAU": "Y", "UAC": "Y", "UAA": "*", "UAG": "*",
    "CAU": "H", "CAC": "H", "CAA": "Q", "CAG": "Q",
    "AAU": "N", "AAC": "N", "AAA": "K", "AAG": "K",
    "GAU": "D", "GAC": "D", "GAA": "E", "GAG": "E",
    "UGU": "C", "UGC": "C", "UGA": "*", "UGG": "W",
    "CGU": "R", "CGC": "R", "CGA": "R", "CGG": "R",
    "AGU": "S", "AGC": "S", "AGA": "R", "AGG": "R",
    "GGU": "G", "GGC": "G", "GGA": "G", "GGG": "G",
}

#check that DNA is valid
def is_valid(dna):
    return len(dna)>0 and len(dna) % 3 == 0 and set(dna) <= set("ATGC")

#Transcription
def transcribe(dna):
    if not is_valid(dna):
        raise ValueError("Invalid DNA sequence")
    return dna.replace("T", "U")

#Translation
def translate(mrna):
    protein=""
    for i in range(0, len(mrna) -2, 3):
        codon = mrna[i:i+3]
        if len(codon) < 3:
            break
        amino_acid = codon_table[codon]
        if amino_acid == "*":
            print(codon, "-> Stop codon")
            break
        print(codon, "->", amino_acid)
        protein += amino_acid
    return protein

#main program
dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

if is_valid(dna):
    mrna = transcribe(dna)
    print("Transcribed mRNA:", mrna)

    start = mrna.find("AUG")
    if start != -1:
        protein = translate(mrna[start:])
        print("Translated Protein:", protein)
    else:
        print("No start codon (AUG) found in the mRNA sequence.")
else:
    print("Invalid DNA sequence. Please enter a valid sequence containing only A, T, G, and C, and ensure its length divisible by 3.")