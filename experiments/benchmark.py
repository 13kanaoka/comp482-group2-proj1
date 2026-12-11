import csv
import gzip
import os
import time
from huffman.codec import compress, decompress


datasets = [
    "udhr.txt",
    "constitution.txt",
    "difflib.py",
    "alice29.txt",
    "asyoulik.txt"
]

trials = 5

os.makedirs("results", exist_ok=True)

with open("results/benchmark_results.csv", "w", newline="") as output:
    writer = csv.writer(output)

    writer.writerow([
        "Dataset",
        "Original Bytes",
        "Compressed Bytes",
        "Compression Ratio",
        "Storage Saved (%)",
        "Compression Time (ms)",
        "Decompression Time (ms)",
        "Decompressed Bytes",
        "Identical",
        "GZIP Bytes",
        "GZIP Savings (%)"
    ])

    for dataset in datasets:


        # Read dataset
        with open("datasets/" + dataset, "rb") as file:
            data = file.read()

        compression_time = 0
        decompression_time = 0
        identical = True

        # Run repeated trials
        for i in range(trials):

            # Measure compression time
            start = time.perf_counter()
            compressed = compress(data)
            compression_time += time.perf_counter() - start



            # Measure decompression time
            start = time.perf_counter()
            decompressed = decompress(compressed)
            decompression_time += time.perf_counter() - start

            # Verify correctness
            if decompressed != data:
                identical = False

        # Calculate file sizes
        original_size = len(data)
        compressed_size = len(compressed)


        # GZIP compression
        gzip_size = len(gzip.compress(
            data, compresslevel=9, mtime=0
        ))

        # Calculate compression efficiency
        ratio = compressed_size / original_size
        savings = (1 - ratio) * 100
        gzip_savings = (1 - gzip_size / original_size) * 100

        # Calculate average runtime in milliseconds
        avg_compression = compression_time / trials * 1000
        avg_decompression = decompression_time / trials * 1000



        # Save results
        writer.writerow([
            dataset,
            original_size,
            compressed_size,
            round(ratio, 4),
            round(savings, 2),
            round(avg_compression, 3),
            round(avg_decompression, 3),
            len(decompressed),
            identical,
            gzip_size,
            round(gzip_savings, 2)
        ])

        # Display results
        print(dataset)
        print("Original bytes:", original_size)
        print("Compressed bytes:", compressed_size)
        print("Storage saved:", round(savings, 2), "%")
        print("Compression time:", round(avg_compression, 3), "ms")
        print("Decompression time:", round(avg_decompression, 3), "ms")
        print("Identical:", identical)
        print("GZIP bytes:", gzip_size)
        print()



print("Results saved to results/benchmark_results.csv")
