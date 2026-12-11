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
