import random
import copy
import math
import numpy as np
import pandas as pd
def generate_students():
    data = []
    for i in range(10):
        data.append({
            "id": i+1,
            "marks": random.randint(40,100),
            "attendance": random.randint(50,100),
            "scores": [random.randint(10,30), random.randint(10,20)]
        })
    return data
def mutate(data, roll):
    rule = roll % 3
    if rule == 0:
        rule = 1
    for i in range(len(data)):
        if i % rule == 0:
            data[i]["marks"] += math.sqrt(data[i]["marks"])
            data[i]["scores"][0] += 5
            data[i]["attendance"] -= 5
def manual_mean(data):
    total = 0
    for s in data:
        total += s["marks"]
    return total / len(data)
def analyze(original, modified):
    om = manual_mean(original)
    marks = []
    for s in modified:
        marks.append(s["marks"])
    mean = np.mean(marks)
    std = np.std(marks)
    drift = abs(om - mean)
    return mean, std, drift
roll = int(input("Enter roll number: "))
original = generate_students()
shallow = original.copy()
deep = copy.deepcopy(original)
print(pd.DataFrame(original))
mutate(shallow, roll)
mean, std, drift = analyze(original, shallow)
print("\nShallow Copy:")
print(pd.DataFrame(shallow))
print((mean, drift, std))
mutate(deep, roll)
mean, std, drift = analyze(original, deep)
print("\nDeep Copy:")
print(pd.DataFrame(deep))
print((mean, drift, std))
if original == shallow:
    print("Copy Failure Detected")
elif drift > 5:
    print("Critical Drift")
elif drift > 2:
    print("Minor Drift")
else:
    print("Stable Data")