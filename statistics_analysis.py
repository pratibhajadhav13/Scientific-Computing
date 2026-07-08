import statistics

# Sample scientific dataset
values = [12, 15, 18, 22, 25, 28, 31]

print("Dataset:", values)
print("Mean:", statistics.mean(values))
print("Median:", statistics.median(values))
print("Standard Deviation:", round(statistics.stdev(values), 2))
print("Minimum:", min(values))
print("Maximum:", max(values))
