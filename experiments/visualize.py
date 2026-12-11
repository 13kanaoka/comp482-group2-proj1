import csv
import os
import matplotlib.pyplot as plt


datasets = []
original_bits = []
fixed_bits = []
huffman_bits = []
original_savings = []
fixed_savings = []

os.makedirs("results/graphs", exist_ok=True)

# Read experimental results
with open("results/dataset_analysis.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        datasets.append(row["Dataset"])
        original_bits.append(int(row["Original Bits"]))
        fixed_bits.append(int(row["Fixed-Length Bits"]))
        huffman_bits.append(int(row["Huffman Bits"]))
        original_savings.append(float(row["Savings vs Original (%)"]))
        fixed_savings.append(float(row["Savings vs Fixed-Length (%)"]))


# Graph 1: Encoding size comparison
x = range(len(datasets))

plt.figure(figsize=(10, 6))

plt.bar(
    [i - 0.25 for i in x],
    original_bits,
    width=0.25,
    label="Original"
)

plt.bar(
    x,
    fixed_bits,
    width=0.25,
    label="Fixed-Length"
)

plt.bar(
    [i + 0.25 for i in x],
    huffman_bits,
    width=0.25,
    label="Huffman"
)

plt.xticks(x, datasets)
plt.xlabel("Dataset")
plt.ylabel("Size (bits)")
plt.title("Theoretical Encoding Size Comparison")
plt.legend()
plt.tight_layout()

plt.savefig("results/graphs/encoding_comparison.png")
plt.close()


# Graph 2: Percentage of storage saved
plt.figure(figsize=(10, 6))

plt.bar(
    [i - 0.2 for i in x],
    original_savings,
    width=0.4,
    label="Compared to Original"
)

plt.bar(
    [i + 0.2 for i in x],
    fixed_savings,
    width=0.4,
    label="Compared to Fixed-Length"
)

plt.xticks(x, datasets)
plt.xlabel("Dataset")
plt.ylabel("Storage Saved (%)")
plt.title("Theoretical Huffman Compression Savings")
plt.legend()
plt.tight_layout()

plt.savefig("results/graphs/compression_savings.png")
plt.close()

print("Graphs saved to results/graphs/")

#---------

# Read final benchmark results
original_bytes = []
compressed_bytes = []
compression_times = []
decompression_times = []
huffman_savings = []
gzip_savings = []
datasets = []

with open("results/benchmark_results.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        datasets.append(row["Dataset"])
        original_bytes.append(int(row["Original Bytes"]))
        compressed_bytes.append(int(row["Compressed Bytes"]))
        compression_times.append(float(row["Compression Time (ms)"]))
        decompression_times.append(float(row["Decompression Time (ms)"]))
        huffman_savings.append(float(row["Storage Saved (%)"]))
        gzip_savings.append(float(row["GZIP Savings (%)"]))


x = range(len(datasets))


# Graph 3: Actual compression size
plt.figure(figsize=(10, 6))

plt.bar(
    [i - 0.2 for i in x],
    original_bytes,
    width=0.4,
    label="Original"
)

plt.bar(
    [i + 0.2 for i in x],
    compressed_bytes,
    width=0.4,
    label="Huffman"
)

plt.xticks(x, datasets)
plt.xlabel("Dataset")
plt.ylabel("File size (bytes)")
plt.title("Actual Compression Size Comparison")
plt.legend()
plt.tight_layout()

plt.savefig("results/graphs/actual_compression.png")
plt.close()


# Graph 4: Runtime performance
plt.figure(figsize=(10, 6))

plt.scatter(
    original_bytes,
    compression_times,
    label="Compression"
)

plt.scatter(
    original_bytes,
    decompression_times,
    label="Decompression"
)

plt.xlabel("Original file size (bytes)")
plt.ylabel("Average execution time (ms)")
plt.title("Runtime Performance")
plt.legend()
plt.tight_layout()

plt.savefig("results/graphs/runtime_performance.png")
plt.close()


# Graph 5: GZIP comparison
plt.figure(figsize=(10, 6))

plt.bar(
    [i - 0.2 for i in x],
    huffman_savings,
    width=0.4,
    label="Huffman"
)

plt.bar(
    [i + 0.2 for i in x],
    gzip_savings,
    width=0.4,
    label="GZIP"
)

plt.xticks(x, datasets)
plt.xlabel("Dataset")
plt.ylabel("Storage saved (%)")
plt.title("Huffman vs. GZIP Compression")
plt.legend()
plt.tight_layout()

plt.savefig("results/graphs/gzip_comparison.png")
plt.close()

print("Final graphs saved to results/graphs/")

