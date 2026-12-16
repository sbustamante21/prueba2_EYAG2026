import os
import subprocess

def main():
    # list all fastq files in the previous directory
    fastq_files = [f for f in os.listdir("..") if f.endswith(".fastq")]

    for fq_file in fastq_files:
        print(f"Processing {fq_file}")
        # make the command for bowtie2
        bowtie2_cmd = f"bowtie2 -x ../org_genome_idx -U ../{fq_file} -S ../{fq_file.replace('.fastq', '.sam')}"
        subprocess.run(bowtie2_cmd, shell=True, check=True)
        # pass from sam to BAM using samtools
        samtools_view_cmd = f"samtools view -b -o ../{fq_file.replace('.fastq', '.bam')} ../{fq_file.replace('.fastq', '.sam')}"
        subprocess.run(samtools_view_cmd, shell=True, check=True)
        # sort the BAM file
        samtools_sort_cmd = f"samtools sort -o ../{fq_file.replace('.fastq', '_sorted.bam')} ../{fq_file.replace('.fastq', '.bam')}"
        subprocess.run(samtools_sort_cmd, shell=True, check=True)
        # delete the intermediate SAM and BAM files to save space
        os.remove(f"../{fq_file.replace('.fastq', '.sam')}")
        os.remove(f"../{fq_file.replace('.fastq', '.bam')}")

        # run bcf tools to detect if there is a SNP at position 500
        bcftools_cmd = f"bcftools mpileup -Ou -f ../original_genome.fasta ../{fq_file.replace('.fastq', '_sorted.bam')} | bcftools call -mv -Oz -o ../{fq_file.replace('.fastq', '_variants.vcf.gz')}"
        subprocess.run(bcftools_cmd, shell=True, check=True)


if __name__ == "__main__":
    main()