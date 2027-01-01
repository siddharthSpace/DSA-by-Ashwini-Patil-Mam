import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import re


marks = np.array([75,55,69,43,25,89,33])

print("Maximum : ", np.max(marks))
print("Minimum :", np.min(marks))
print("Average :", np.mean(marks))
print("Sum :", np.sum(marks))
print("Std deviation:", np.std(marks))
print("Sorted array", np.sort(marks))