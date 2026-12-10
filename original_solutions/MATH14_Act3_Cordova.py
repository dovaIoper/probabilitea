# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 3
# Activity Title: Sampling Distributions by Enumeration
# Date: December 8, 2026

import math
from itertools import combinations
from collections import Counter
from statistics import median
from fractions import Fraction
def distribution(values):
    counts = Counter(values)
    total = sum(counts.values())
    return [(v, f, Fraction(f,total)) for v,f in sorted(counts.items())]

def moments(dist):
    expected = sum(v*p for v,f,p in dist)
    variance = sum((v-expected)**2*p for v,f,p in dist)
    return expected, variance

def sampling(population, n):
    samples = list(combinations(population,n))
    means = [Fraction(sum(s),n) for s in samples]
    medians = [Fraction(median(s)) for s in samples]
    return samples, means, medians

def show_distribution(dist):
    print('Value       Frequency  Probability')
    for v,f,p in dist:
        print(f'{float(v):8.2f}{f:12d}{float(p):13.4f}')


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 3 - SAMPLING DISTRIBUTIONS BY ENUMERATION")
    print("=" * 60)
    population = [2,4,6,8,10]
    N = len(population)
    mu = sum(population)/N
    variance = sum((x-mu)**2 for x in population)/N
    print('Given population (hours):',population)
    print(f'Items 1-2: mean={mu:.2f} h, variance={variance:.2f} h^2, SD={math.sqrt(variance):.2f} h')
    results = {}
    for n in (2,3):
        samples, means, medians = sampling(population,n)
        print(f'Items {"3-6" if n==2 else "7-10"}: n={n}, combinations={math.comb(N,n)}')
        print('Sample | Values | Mean | Median')
        for i,s in enumerate(samples):
            print(f'{i+1:2} | {s} | {float(means[i]):.2f} | {float(medians[i]):.2f}')
        for label,values in [('Mean',means),('Median',medians)]:
            dist = distribution(values)
            print(label,'sampling distribution')
            show_distribution(dist)
            expected,var = moments(dist)
            results[n,label] = (expected,var)
            print(f'E={float(expected):.2f} h; Var={float(var):.2f} h^2; unbiased={math.isclose(expected,mu)}')
        theoretical = variance/n*(N-n)/(N-1)
        print(f'FPC variance={theoretical:.2f} h^2; agrees={math.isclose(results[n,"Mean"][1],theoretical)}')
    mean_var = results[3,'Mean'][1]
    median_var = results[3,'Median'][1]
    print('Item 10: Sample mean is more efficient because both estimators are unbiased here and the mean has lower variance.')
    compare([('1',6,mu,.005,2),('2 variance',8,variance,.005,2),('6',6,results[2,'Mean'][0],.005,2),('9',6,results[3,'Median'][0],.005,2),('10 mean variance',1.33,mean_var,.005,2),('10 median variance',2.40,median_var,.005,2)])

if __name__ == "__main__":
    main()
