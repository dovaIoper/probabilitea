# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 2
# Activity Title: Joint Probability Distribution f(x, y)
# Date: December 8, 2026

import math
def marginals(f):
    mx, my = {}, {}
    for (x, y), prob in f.items():
        mx[x] = mx.get(x, 0) + prob
        my[y] = my.get(y, 0) + prob
    return mx, my


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 2 - JOINT PROBABILITY DISTRIBUTION F(X, Y)")
    print("=" * 60)
    f = {(0,0):.06,(0,1):.08,(0,2):.02,(1,0):.10,(1,1):.18,(1,2):.06,(2,0):.12,(2,1):.26,(2,2):.12}
    print('Supplementary Part A: multiplication rule')
    print(f'Item 1: {.92*.88:.4f}')
    print(f'Item 2: {1/6*3/6:.4f}')
    print('Given distribution:', f)
    total = sum(f.values())
    valid = all(v >= 0 for v in f.values()) and math.isclose(total, 1)
    print(f'Item 3: total={total:.4f}; nonnegative={all(v>=0 for v in f.values())}; valid={valid}')
    mx, my = marginals(f)
    for item, marginal in [(4,mx),(5,my)]:
        print(f'Item {item}: Value | Probability')
        for k,v in marginal.items():
            print(f'{k:5} | {v:.4f}')
    a = f[1,2]
    b = sum(v for (x,y),v in f.items() if x<=1)
    c = sum(v for (x,y),v in f.items() if x==y)
    cells = {k:v for k,v in f.items() if sum(k)<=2}
    d = sum(cells.values())
    ex = sum(x*v for x,v in mx.items())
    ey = sum(y*v for y,v in my.items())
    e = f[2,1]/mx[2]
    for label,value in [('6: P(X=1,Y=2)',a),('7: P(X<=1)',b),('8: P(X=Y)',c),('9: P(X+Y<=2)',d),('11: P(Y=1 | X=2)',e)]:
        print(f'Item {label} = {value:.4f}')
    print('Item 9 cells:', cells)
    print(f'Item 10: E(X)={ex:.2f}, E(Y)={ey:.2f}')
    product = mx[0]*my[0]
    print(f'Item 12: f(0,0)={f[0,0]:.4f}, product={product:.4f}')
    if math.isclose(f[0,0],product):
        print('Cell agrees; this alone does not prove independence.')
    else:
        print('Not independent')
    compare([('6',.06,a,.00005,4),('7',.50,b,.00005,4),('8',.36,c,.00005,4),('9',.56,d,.00005,4),('11',.52,e,.00005,4)])

if __name__ == "__main__":
    main()
