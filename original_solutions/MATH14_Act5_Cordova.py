# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 5
# Activity Title: Point Estimation and Margin of Error
# Date: December 8, 2026

import math
from itertools import combinations
from statistics import median, pvariance
def se_mean(s,n):
    return s/math.sqrt(n)

def se_prop(phat,n):
    return math.sqrt(phat*(1-phat)/n)

def margin_of_error(se,z=1.96):
    return z*se

def minimum_size(s,target,z=1.96):
    formula = math.ceil((z*s/target)**2)
    n = 1
    while margin_of_error(se_mean(s,n),z)>target:
        n += 1
    return formula,n


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 5 - POINT ESTIMATION AND MARGIN OF ERROR")
    print("=" * 60)
    n,xbar,s = 64,40.2,1.6
    print(f'Given cement: n={n}, mean={xbar}, s={s}')
    se = se_mean(s,n)
    moe = margin_of_error(se)
    print(f'Item 1: estimate={xbar:.2f} kg')
    print(f'Item 2: SE={se:.2f} kg')
    print(f'Item 3: margin={moe:.2f} kg')
    print(f'Item 4: {xbar:.2f} +/- {moe:.2f} kg (95% confidence margin)')
    n,x = 250,165
    print(f'Given students: n={n}, successes={x}')
    phat = x/n
    sep = se_prop(phat,n)
    mp = margin_of_error(sep)
    print(f'Item 5: estimate={phat:.4f}')
    print(f'Item 6: SE={sep:.4f}')
    print(f'Item 7: margin={mp:.4f} or {mp*100:.2f} percentage points')
    print(f'Item 8: {phat:.4f} +/- {mp:.4f}; {phat*100:.2f}% +/- {mp*100:.2f} percentage points')
    samples = list(combinations([2,4,6,8,10],3))
    vm = pvariance([sum(t)/3 for t in samples])
    vd = pvariance([median(t) for t in samples])
    print(f'Item 9 (supplementary): mean variance={vm:.2f}, median variance={vd:.2f}; both unbiased here; mean more efficient.')
    a,b = minimum_size(s,.20)
    print(f'Item 10: formula={a} bags; loop={b} bags; agree={a==b}')
    print(f'Margin at n={a}: {margin_of_error(se_mean(s,a)):.6f} kg')
    compare([('2',.20,se,.005,2),('3',.39,moe,.005,2),('5',.66,phat,.00005,4),('7 percentage points',5.87,mp*100,.005,2),('10',246,a,0,0)])

if __name__ == "__main__":
    main()
