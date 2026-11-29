ADAPTER = "GATGACGGTGT"
MIN_LENGTH = 30
with open ("data/sea_lion.fastq", "r") as infile,\
    open ("results/clean_reads.fastq", "w") as out_fastq,\
    open ("results/clean_reads.fasta", "w") as out_fasta:

    total_reads = 0
    passed_qc = 0
    trimmed_reads = 0
    discarded_short = 0

    while True:
        header = infile.readline().strip()
        if not header:
            break

        sequence = infile.readline().strip()
        plus = infile.readline().strip()
        quality = infile.readline().strip()

        total_reads = total_reads + 1

        if "#" in quality or "!" in quality or "?" in quality:
            continue

        if ADAPTER in sequence:
            pos = sequence.find(ADAPTER)
            sequence = sequence[:pos]
            quality = quality[:pos]
            trimmed_reads = trimmed_reads + 1
            

        if len(sequence)<MIN_LENGTH:
            discarded_short = discarded_short + 1
            continue

        passed_qc = passed_qc + 1

        out_fastq.write(f"{header}\n{sequence}\n{plus}\n{quality}\n")

        fasta_header = header.replace("@", ">")
        out_fasta.write(f"{fasta_header}\n{sequence}\n")

    with open ("results/pipeline_summary_report.txt","w") as report:
        report.write(f"---FASTQ QC & ADAPTER TRIMMING REPORT---\n")
        report.write(f"Total Processed Reads: {total_reads}\n")
        report.write(f"Reads discarded(Bad quality): {total_reads - passed_qc - discarded_short}\n")
        report.write(f"Reads discarded(Too short): {discarded_short}\n")
        report.write(f"Reads that had Adapters Trimmed: {trimmed_reads}\n")
        report.write(f"Total high quality reads saved: {passed_qc}\n")

        print("PIPELINE COMPLETE! check the results folder.")
