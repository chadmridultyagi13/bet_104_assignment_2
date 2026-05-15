# Law of Large Numbers — Snakemake Workflow

This project demonstrates the **Law of Large Numbers** using a Snakemake-based workflow.

Random integers are repeatedly sampled from the range `1` to `n`, and their sample means are calculated for different sample sizes. As the sample size increases, the sample means gradually converge toward the expected value.

For this experiment, `n = 2000`.

---

## Project Structure

```text
bet_104_assignment_2/
│
├── workflow/
│   ├── simulate_distribution.py
│   └── visualize_results.py
│
├── outputs/
│   └── mean_distribution_n2000.png
│
├── intermediate/
│
├── Snakefile
├── config.yaml
├── README.md
└── .gitignore
```

---

## Workflow

The workflow consists of two main stages:

### 1. Simulation

`simulate_distribution.py`
- generates random integers from `1` to `n`
- computes sample means
- repeats the simulation multiple times
- stores intermediate results as TSV files

### 2. Visualization

`visualize_results.py`
- reads the generated TSV files
- groups values according to sample size
- creates boxplots using matplotlib

---

## Running the Workflow

Run the complete workflow:

```bash
snakemake --cores 1
```

Force rerun all rules:

```bash
snakemake -F --cores 1
```

Preview workflow execution:

```bash
snakemake -n
```

---

## Configuration

Workflow parameters are stored inside `config.yaml`.

Example configuration:

```yaml
n: 2000
k_values: [5, 10, 25, 50, 100, 200, 1000, 2000]
n_repeats: 10
```

| Parameter | Description |
|---|---|
| `n` | Upper bound of the random sampling range |
| `k_values` | Different sample sizes tested |
| `n_repeats` | Number of repetitions for each sample size |

---

## Results

The generated visualization is shown below:

![Law of Large Numbers](outputs/mean_distribution_n2000.png)

The graph shows that:
- smaller sample sizes produce highly variable sample means
- larger sample sizes produce more stable averages
- as the number of samples increases, the observed mean becomes more consistent

This behavior demonstrates the Law of Large Numbers.

---

## Dependencies

Install required packages using Conda:

```bash
conda install -c conda-forge -c bioconda snakemake matplotlib
```

---

## Author

**Mridul Tyagi**  
Enrollment Number: **23124016**

GitHub: [chadmridultyagi13](https://github.com/chadmridultyagi13)