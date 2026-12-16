# Simulate reads from a reference genome using WGSIM

import subprocess

def main():
    # load mutated genome from FASTA file
    with open("../mutated_genome.fasta", "r") as f:
        lines = f.readlines()
        mutated_genome = ''.join(line.strip() for line in lines if not line.startswith(">"))
    qualities = [40, 35, 30, 25, 20, 15, 10, 5]
    nreads = 300
    read_length = 100

    for q in qualities:
        error_rate = 10 ** (-q / 10)
        # make WGSIM command
        wgsim_cmd = f"wgsim -e {error_rate} -N {nreads} -1 {read_length} -2 {read_length} -r 0 -R 0 -X 0 -S 67 ../mutated_genome.fasta ../reads_q{q}.fastq ../discard_this_q{q}.fastq"
        # execute wgsim command
        subprocess.run(wgsim_cmd, shell=True, check=True)
    print("Finished simulating reads with WGSIM.")
if __name__ == "__main__":
    main()