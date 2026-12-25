import random
import statistics
# make a list
batch = []
# making seed
random.seed(1)
# make aloop 20 so it can generate
for _ in range(20):
    # storing it to a variable
    sample = random.uniform(0.5, 1.0)
    # append list with the variable
    batch.append(sample)
# making mean and median in batch rounded to 2 decimals
median = round(statistics.median(batch),2)
mean = round(statistics.mean(batch),2)
# printing mean and median
print (median)
print (mean)