import random


def make_genome_seq(gen_len=1000):
    """Generate a random genome sequence of specified length."""
    import random
    bases = ['A', 'T', 'C', 'G']
    return ''.join(random.choice(bases) for _ in range(gen_len))

def insert_snp(genome_seq, snp_pos=500):
    """Insert a single nucleotide polymorphism (SNP) at the specified position."""
    if snp_pos < 0 or snp_pos >= len(genome_seq):
        raise ValueError("SNP position is out of bounds.")
    
    original_base = genome_seq[snp_pos]
    bases = ['A', 'T', 'C', 'G']
    bases.remove(original_base)  # Remove the original base to ensure a change
    new_base = random.choice(bases)
    
    # Create the new genome sequence with the SNP
    new_genome_seq = genome_seq[:snp_pos] + new_base + genome_seq[snp_pos + 1:]
    return new_genome_seq

def main():
    original_genome = make_genome_seq(1000)
    mutated_genome = insert_snp(original_genome, 500)

    # save original genome and mutated genome each to a FASTA file
    with open("../original_genome.fasta", "w") as f:
        f.write(">Original Genome\n")
        f.write(original_genome + "\n")

    with open("../mutated_genome.fasta", "w") as f:
        f.write(">Mutated Genome with SNP at position 500\n")
        f.write(mutated_genome + "\n")


if __name__ == "__main__":
    main()