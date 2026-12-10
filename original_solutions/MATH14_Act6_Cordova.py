# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 6
# Activity Title: Confidence Intervals
# Date: December 8, 2026

import math
def ci_mean(xbar,s,n,z):
    margin = z*s/math.sqrt(n)
    return xbar-margin,xbar+margin

def ci_prop(x,n,z):
    p = x/n
    margin = z*math.sqrt(p*(1-p)/n)
    return p-margin,p+margin


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 6 - CONFIDENCE INTERVALS")
    print("=" * 60)
    xbar,s,n = 28.6,3.2,45
    print(f'Given concrete: mean={xbar}, s={s}, n={n}')
    se = s/math.sqrt(n)
    print(f'Item 1: SE={se:.2f} MPa')
    print('Items 2-4: Level | z | Lower | Upper | Width (MPa)')
    intervals = {}
    for level,z in [(90,1.645),(95,1.96),(99,2.58)]:
        lo,hi = ci_mean(xbar,s,n,z)
        intervals[level] = (lo,hi)
        print(f'{level}% | {z:.3f} | {lo:.2f} | {hi:.2f} | {hi-lo:.2f}')
    print('Item 5: 90% < 95% < 99% by width. Higher confidence sacrifices precision.')
    x,n = 148,400
    p = x/n
    sep = math.sqrt(p*(1-p)/n)
    lo,hi = ci_prop(x,n,1.96)
    print(f'Given commute: successes={x}, n={n}')
    print(f'Item 6: p={p:.4f}, SE={sep:.4f}')
    print(f'Item 7: ({lo:.4f}, {hi:.4f})')
    print(f'Item 8: We are 95% confident the population proportion is between {lo*100:.2f}% and {hi*100:.2f}%.')
    threshold = .40
    if lo <= threshold <= hi:
        print('Item 9: 0.40 lies inside the interval; insufficient evidence to support more than 40%.')
    elif lo > threshold:
        print('Item 9: Interval above 0.40; supports the claim.')
    else:
        print('Item 9: Interval below 0.40; evidence against the claim.')
    print('Item 10: In repeated sampling, about 95% of intervals constructed this way contain the fixed parameter.')
    print('Item 11: Lecture 8, page 5: It is as narrow as possible. It has a large confidence coefficient, near 1.')
    compare([('1',.48,se,.005,2),('3 lower',27.67,intervals[95][0],.005,2),('3 upper',29.53,intervals[95][1],.005,2),('6 proportion',.37,p,.00005,4),('8 lower percent',32.27,lo*100,.005,2),('8 upper percent',41.73,hi*100,.005,2)])

if __name__ == "__main__":
    main()
