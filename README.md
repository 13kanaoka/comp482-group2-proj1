# Huffman File Compressor

## Group 2 Members: 
Jason Quemquem, Ian Carroll, Matt Rohde, Ethan Gonzalez, Nick Karas, Yunior Velasquez Hernandez



## ----- Experiments -----

All commands should be run from the root directory of the repository.

### Dependencies

Install Matplotlib for generating graphs:

```bash
python3 -m pip install matplotlib
```

### Theoretical Compression Analysis

```bash
python3 -m experiments.analyze_datasets
```

Compares original encoding, fixed-length encoding, and theoretical
Huffman encoding across five datasets.

Results: results/dataset_analysis.csv

### Compression Benchmark

```bash
python3 -m experiments.benchmark
```

Measures actual compressed file sizes, compression ratios,
storage savings, compression and decompression runtimes,
lossless correctness, and GZIP compression.

Each Huffman runtime experiment is repeated five times,
and the average execution time is recorded.

Runtime measurements exclude disk reading and writing.

Compression ratio is calculated as compressed bytes
divided by original bytes. A lower ratio is better.

GZIP is tested using compression level 9.

Results: results/benchmark_results.csv

### Visualizations

After running both experiments above:

```bash
python3 -m experiments.visualize
```

Generates graphs comparing encoding sizes, compression
savings, actual compressed file sizes, runtime performance,
and GZIP compression.

Results: results/graphs/

### Run All Experiments

```bash
python3 -m experiments.analyze_datasets && python3 -m experiments.benchmark && python3 -m experiments.visualize
```
