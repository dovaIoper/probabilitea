# Name: Cordova, Alyzza Reema M.
# Course: Bachelor of Science in Computer Engineering
# Year and Section: BSCpE 3-2
# Subject: MATH 14 - Engineering Data Analysis
# Activity Number: 1
# Activity Title: Joint Probability Table
# Date: December 8, 2026

import math
def calculate(counts):
    rows = {d: sum(v.values()) for d, v in counts.items()}
    cols = {c: sum(v[c] for v in counts.values()) for c in counts['Laptop']}
    total = sum(rows.values())
    joint = {d: {c: v / total for c, v in row.items()} for d, row in counts.items()}
    return rows, cols, total, joint


def compare(rows):
    print("\nVERIFIED MANUAL REFERENCE SOLUTIONS VS PYTHON")
    print("Digital reference answers; actual handwritten work is not yet verified.")
    for item, manual, result, tolerance, digits in rows:
        difference = abs(manual - result)
        status = "Agree (within rounding)" if difference <= tolerance else "Review"
        print(f"{item}: manual={manual:.{digits}f}, Python={result:.{digits}f}, difference={difference:.6f}, {status}")

def main():
    print("MATH 14 - ENGINEERING DATA ANALYSIS")
    print("ACTIVITY 1 - JOINT PROBABILITY TABLE")
    print("=" * 60)
    counts = {'Laptop': {'CpE': 54, 'IT': 66}, 'Desktop': {'CpE': 30, 'IT': 22}, 'Tablet': {'CpE': 10, 'IT': 18}}
    rows, cols, total, joint = calculate(counts)
    print('Item 1: Frequency table')
    print(f"{'Device':12}{'CpE':>10}{'IT':>10}{'Total':>10}")
    for d, row in counts.items():
        print(f"{d:12}{row['CpE']:10}{row['IT']:10}{rows[d]:10}")
    print(f"{'Total':12}{cols['CpE']:10}{cols['IT']:10}{total:10}")
    print('Item 2: Joint probability table')
    print(f"{'Device':12}{'CpE':>10}{'IT':>10}{'Total':>10}")
    for d, row in joint.items():
        print(f"{d:12}{row['CpE']:10.4f}{row['IT']:10.4f}{rows[d]/total:10.4f}")
    print(f"{'Total':12}{cols['CpE']/total:10.4f}{cols['IT']/total:10.4f}{total/total:10.4f}")
    a = joint['Laptop']['CpE']
    b = rows['Laptop']/total
    c = cols['IT']/total
    d = rows['Tablet']/total + c - joint['Tablet']['IT']
    e = counts['Desktop']['CpE']/rows['Desktop']
    for label, value in [('3: P(CpE and Laptop)',a),('4: P(Laptop)',b),('4: P(IT)',c),('5: P(Tablet or IT)',d),('6: P(CpE | Desktop)',e)]:
        print(f'Item {label} = {value:.4f}')
    print('Item 6 interpretation: proportion of desktop users who are CpE students.')
    product = b * cols['CpE']/total
    print(f'Item 7: joint={a:.4f}, product={product:.4f}')
    if math.isclose(a, product):
        print('Independent')
    else:
        print('Not independent')
    compare([('3',.2700,a,.00005,4),('4 Laptop',.6000,b,.00005,4),('4 IT',.5300,c,.00005,4),('5',.5800,d,.00005,4),('6',.5769,e,.00005,4)])

if __name__ == "__main__":
    main()
