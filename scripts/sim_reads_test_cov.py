# Simulate reads from a reference genome using WGSIM

import subprocess

def main():
    # load mutated genome from FASTA file
    with open("../mutated_genome.fasta", "r") as f:
        lines = f.readlines()
        mutated_genome = ''.join(line.strip() for line in lines if not line.startswith(">"))
    coverages = [30, 25, 20, 15, 10, 5]
    read_length = 100
    genome_length = len(mutated_genome)
    error_rate = 10 ** (-10 / 10)

    for c in coverages:
        nreads = int(c * genome_length / (read_length))
        # make WGSIM command
        wgsim_cmd = f"wgsim -e {error_rate} -N {nreads} -1 {read_length} -2 {read_length} -r 0 -R 0 -X 0 -S 67 ../mutated_genome.fasta ../test_coverage/reads_c{c}.fastq ../test_coverage/discard_this_c{c}.fastq"
        # execute wgsim command
        subprocess.run(wgsim_cmd, shell=True, check=True)
    print("Finished simulating reads with WGSIM.")
if __name__ == "__main__":
    main()
