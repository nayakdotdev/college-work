# NumPy Statistical Analysis:
# Generate a NumPy array containing 1000 randomly generated floating-point numbers.
# Design functions to perform the following tasks:
# a. Generate the array and calculate its mean, median and standard deviation.
# b. Calculate the minimum, maximum and range of the data.
# c. Count the number of values that lie within one, two and three standard deviations
# from the mean.
# d. Store the calculated statistical information and counts in a dictionary.
# e. Display the dictionary from outside the analysis function.

import numpy as np
def analyze():
    arr=np.random.random(1000)
    mean=np.mean(arr)
    median=np.median(arr)
    std=np.std(arr)
    minimum=np.min(arr)
    maximum=np.max(arr)
    stats={
        "Mean":mean,
        "Median":median,
        "Standard Deviation":std,
        "Minimum":minimum,
        "Maximum":maximum,
        "Range":maximum-minimum,
        "Within 1 SD":np.sum((arr>=mean-std)&(arr<=mean+std)),
        "Within 2 SD":np.sum((arr>=mean-2*std)&(arr<=mean+2*std)),
        "Within 3 SD":np.sum((arr>=mean-3*std)&(arr<=mean+3*std))
    }
    return stats
result=analyze()
for key,value in result.items():
    print(f"{key}: {value:.4f}" if isinstance(value,float) else f"{key}: {value}")