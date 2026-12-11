import csv
import os
from collections import Counter
from huffman.tree import code_lengths


datasets = [
    "udhr.txt",
    "constitution.txt",
    "difflib.py",
    "alice29.txt",
    "asyoulik.txt"
]

os.makedirs("results", exist_ok=True)

with open("results/dataset_analysis.csv", "w", newline="") as output:
    writer = csv.writer(output)

    writer.writerow([
        "Dataset",
        "Original Bytes",
        "Unique Bytes",
        "Original Bits",
        "Fixed-Length Bits",
        "Huffman Bits",
        "Huffman Payload Bytes",
        "Savings vs Original (%)",
        "Savings vs Fixed-Length (%)"
    ])

    for dataset in datasets:

        # Read the dataset as bytes
        with open("datasets/" + dataset, "rb") as file:
            data = file.read()

        # Count byte frequencies
        frequencies = Counter(data)

        original_bytes = len(data)
        unique_bytes = len(frequencies)
        original_bits = original_bytes * 8

        # Calculate fixed-length encoding size
        bits_per_symbol = 0

        if unique_bytes > 0:
            bits_per_symbol = max(1, (unique_bytes - 1).bit_length())

        fixed_bits = original_bytes * bits_per_symbol

        # Generate Huffman code lengths
        lengths = code_lengths(data)

        # Calculate theoretical Huffman encoding size
        huffman_bits = 0

        for symbol in frequencies:
            huffman_bits += frequencies[symbol] * lengths[symbol]

        # Round up to a whole number of bytes
        huffman_bytes = (huffman_bits + 7) // 8

        # Calculate percentage of storage saved
        original_savings = 0
        fixed_savings = 0

        if original_bits > 0:
            original_savings = (
                (original_bits - huffman_bits) / original_bits
            ) * 100

        if fixed_bits > 0:
            fixed_savings = (
                (fixed_bits - huffman_bits) / fixed_bits
            ) * 100

        # Save results to CSV
        writer.writerow([
            dataset,
            original_bytes,
            unique_bytes,
            original_bits,
            fixed_bits,
            huffman_bits,
            huffman_bytes,
            round(original_savings, 2),
            round(fixed_savings, 2)
        ])

        # Display results
        print(dataset)
        print("Original bytes:", original_bytes)
        print("Unique bytes:", unique_bytes)
        print("Original bits:", original_bits)
        print("Fixed-length bits:", fixed_bits)
        print("Huffman bits:", huffman_bits)
        print("Huffman payload bytes:", huffman_bytes)
        print("Savings vs original:", round(original_savings, 2), "%")
        print("Savings vs fixed-length:", round(fixed_savings, 2), "%")
        print()

print("Results saved to results/dataset_analysis.csv")
