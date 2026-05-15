configfile: "config.yaml"

MAX_VALUE = config["n"]

SAMPLE_SIZES = config["k_values"]

SIMULATION_RUNS = config["n_repeats"]


rule all:
    input:f"outputs/mean_distribution_n{MAX_VALUE}.png"


rule run_sampling_experiment:
    output:
        temp(
            "intermediate/sample_distribution_k{k}.tsv"
        )

    params:upper_limit=MAX_VALUE,repetitions=SIMULATION_RUNS

    script:"workflow/simulate_distribution.py"


rule generate_distribution_plot:
    input:
        expand(
            "intermediate/sample_distribution_k{k}.tsv",
            k=SAMPLE_SIZES
        )

    output:f"outputs/mean_distribution_n{MAX_VALUE}.png"
    params:
        upper_limit=MAX_VALUE,
        sample_sizes=SAMPLE_SIZES
    script:"workflow/visualize_results.py"