# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 4
# Activity Title: Central Limit Theorem Applications
# Date: December 8, 2026

import math
from statistics import NormalDist
def z_score(xbar, mu, sigma, n):
    return (xbar-mu)/(sigma/math.sqrt(n))

def probability(mu,sigma,n,lower=None,upper=None):
    nd = NormalDist()
    low = 0 if lower is None else nd.cdf(z_score(lower,mu,sigma,n))
    high = 1 if upper is None else nd.cdf(z_score(upper,mu,sigma,n))
    return high-low

def cutoff(mu,sigma,n,percentile):
    return mu + NormalDist().inv_cdf(percentile)*sigma/math.sqrt(n)


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 4 - CENTRAL LIMIT THEOREM APPLICATIONS")
    print("=" * 60)
    mu,sigma,n = 48,9,36
    print(f'Given electricity: mu={mu}, sigma={sigma}, n={n}')
    print(f'Item 1: mean={mu:.2f} kWh; SE={sigma/math.sqrt(n):.2f} kWh')
    cases = [(2,mu,sigma,n,None,45),(3,mu,sigma,n,50,None),(4,mu,sigma,n,46.5,49.5)]
    mu,sigma,n = 35,8,64
    print(f'Given travel time: mu={mu}, sigma={sigma}, n={n}')
    print(f'Item 5: SE={sigma/math.sqrt(n):.2f} min')
    cases += [(6,mu,sigma,n,36.5,None),(7,mu,sigma,n,33.5,36)]
    # NIST/SEMATECH table: area from zero to |z|. https://www.itl.nist.gov/div898/handbook/eda/section3/eda3671.htm
    references = {2:.5-.47725,3:.5-.40824,4:2*.34134,6:.5-.43319,7:.43319+.34134}
    rows = []
    for item,m,s,k,lo,hi in cases:
        result = probability(m,s,k,lo,hi)
        zl = '-infinity' if lo is None else f'{z_score(lo,m,s,k):.4f}'
        zh = '+infinity' if hi is None else f'{z_score(hi,m,s,k):.4f}'
        print(f'Item {item}: z bounds=({zl}, {zh}); probability={result:.4f}')
        rows.append((str(item),references[item],result,.001,4))
    value = cutoff(mu,sigma,n,.95)
    print(f'Item 8: exact z={NormalDist().inv_cdf(.95):.6f}; cutoff={value:.2f} min')
    print('Item 9: With 64 independent trips and finite variance, the CLT supports an approximately normal sample mean despite skewness.')
    print('Item 10: With only 9 trips and strong skewness, the normal approximation may be unreliable.')
    print('NIST table consulted; differences reflect rounded z-scores and table precision.')
    compare(rows + [('8 cutoff',36.645,value,.005,2)])

if __name__ == "__main__":
    main()
