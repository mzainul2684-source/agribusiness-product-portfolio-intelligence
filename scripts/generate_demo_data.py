"""Generate independent fictional data. No private files are read."""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'synthetic'
YEARS = range(2020, 2026)
# Deliberately invented series for illustrating growth and stability.
PRODUCTS = [
    ('D01', 'Demo Bio A', 'Liter', [410, 500, 610, 744, 905, 1100]),
    ('D02', 'Demo Bio B', 'Liter', [890, 1420, 1110, 1860, 1490, 2630]),
    ('D03', 'Demo Bio C', 'Kg', [230, 250, 265, 282, 307, 330]),
    ('D04', 'Demo Bio D', 'Zak', [760, 1010, 680, 950, 620, 890]),
    ('D05', 'Demo Bio E', 'Liter', [1550, 1775, 2080, 2490, 2925, 3580]),
    ('D06', 'Demo Bio F', 'Kg', [345, 310, 390, 465, 450, 590]),
]
# Missing keys are deliberately absent, not zeros.
MISSING = {('D01', 2022), ('D02', 2020), ('D02', 2021), ('D04', 2024), ('D06', 2025)}
MISMATCH = {('D01', 2025): 1080, ('D03', 2021): 245, ('D04', 2020): 790, ('D04', 2023): 920, ('D05', 2022): 2110, ('D06', 2021): 325, ('D06', 2023): 480}
PRICES = {'D01': [18000, 18500, 18500, 19500, 20000, 21500], 'D03': [42000, 42000, 44500, 45000, 47000, 49000], 'D04': [12500, 13000, None, 13750, 14500, 16000], 'D05': [31000, 32000, 34000, 34000, 36500, 39000], 'D06': [None, None, 56000, 58000, 60000, 62000]}

def write(name, fields, rows):
    with (DATA / name).open('w', encoding='utf-8', newline='') as f:
        w = csv.writer(f); w.writerow(fields); w.writerows(rows)

def main():
    DATA.mkdir(parents=True, exist_ok=True)
    write('products.csv', ['product_id', 'product_name', 'production_unit'], [(i,n,u) for i,n,u,_ in PRODUCTS])
    fields = ['product_id', 'report_year', 'production_volume']
    write('production_baseline.csv', fields, [(i,y,v) for i,n,u,vs in PRODUCTS for y,v in zip(YEARS,vs)])
    write('production_comparison.csv', fields, [(i,y,MISMATCH.get((i,y),v)) for i,n,u,vs in PRODUCTS for y,v in zip(YEARS,vs) if (i,y) not in MISSING])
    write('prices.csv', ['product_id','report_year','average_price','price_unit'], [(i,y,p,u) for i,n,u,_ in PRODUCTS for y,p in zip(YEARS,PRICES.get(i,[None]*6)) if p is not None])
    print('Generated four synthetic input CSV files.')
if __name__ == '__main__': main()
