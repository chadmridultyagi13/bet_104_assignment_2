import csv
from collections import defaultdict
import matplotlib.pyplot as plt
def load_data(input_files):
    grouped_data = defaultdict(list)
    for file_path in input_files:
        with open(file_path, newline="") as file:
            reader = csv.DictReader(file,delimiter="\t")
            for row in reader:
                k = int(row["k"])
                mean = float(row["mean"])
                grouped_data[k].append(mean)
    return grouped_data
def main():
    upper_limit = snakemake.params.upper_limit
    sample_sizes = snakemake.params.sample_sizes
    grouped_data = load_data( snakemake.input)
    plot_values = [
        grouped_data[size]
        for size in sample_sizes
    ]
    labels = [
        f"k = {size}"
        for size in sample_sizes
    ]
    figure, axis = plt.subplots(figsize=(10, 6))
    axis.boxplot(plot_values, tick_labels=labels)
    theoretical_mean = (upper_limit + 1)/ 2
    axis.axhline(y=theoretical_mean,color="red",linestyle="--",label=f"Mean = {theoretical_mean}")
    axis.set_xlabel("Sample Size")
    axis.set_ylabel("Sample Mean")
    axis.set_title( "Law of Large Numbers")
    axis.legend()
    plt.tight_layout()
    figure.savefig( snakemake.output[0],dpi=200)
    plt.close(figure)
if __name__ == "__main__":
    main()