import csv
import random
def generate_sample_mean(sample_size, upper_limit):
    values = []
    for _ in range(sample_size):
        values.append(
            random.randint(1, upper_limit)
        )
    return sum(values)/len(values)
def main():
    sample_size = int(snakemake.wildcards.k)
    upper_limit = snakemake.params.upper_limit
    repetitions = snakemake.params.repetitions
    results = []
    for _ in range(repetitions):
        sample_mean = generate_sample_mean(sample_size,upper_limit)
        results.append(sample_mean)
    with open(snakemake.output[0],"w",newline="") as output_file:
        writer = csv.writer(
            output_file,
            delimiter="\t"
        )
        writer.writerow(["k","mean"])
        for value in results:
            writer.writerow([sample_size,value])
if __name__ == "__main__":
    main()