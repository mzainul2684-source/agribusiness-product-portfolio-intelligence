"""Compare SQL views to Python metrics using SQLite compatibility harness.
This is NOT a MySQL server integration test. MySQL validation is separate.
"""
import math
import sqlite3
from pathlib import Path
from statistics import pstdev
import run_demo

ROOT = Path(__file__).resolve().parents[1]
class StdPop:
    def __init__(self): self.values = []
    def step(self, value):
        if value is not None: self.values.append(value)
    def finalize(self): return pstdev(self.values) if self.values else None

def execute_sql(conn, filename):
    sql = (ROOT/'sql'/filename).read_text(encoding='utf-8')
    sql = '\n'.join(line for line in sql.splitlines() if not line.startswith(('CREATE DATABASE ', 'USE ')))
    sql = sql.replace('CREATE OR REPLACE VIEW','CREATE VIEW').replace('START TRANSACTION;','BEGIN;')
    conn.executescript(sql)

def main():
    audit, annual, portfolio, totals, kpis = run_demo.analyze()
    conn = sqlite3.connect(':memory:')
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA foreign_keys=ON')
    conn.create_aggregate('STDDEV_POP',1,StdPop)
    conn.create_function('POWER',2,math.pow)
    conn.create_function('FLOOR',1,math.floor)
    for name in ('01_demo_schema.sql','02_demo_seed.sql','03_demo_views.sql'): execute_sql(conn,name)
    checks = 0
    def compare(view, expected, keys, fields):
        nonlocal checks
        actual = {tuple(r[k] for k in keys): dict(r) for r in conn.execute('SELECT * FROM '+view)}
        wanted = {tuple(r[k] for k in keys): r for r in expected}
        assert actual.keys()==wanted.keys(), f'{view}: keys differ'
        checks += 1
        for key,r in wanted.items():
            for f in fields:
                a,b=actual[key][f],r[f]
                ok=math.isclose(a,b,rel_tol=1e-9,abs_tol=1e-9) if isinstance(a,(int,float)) and isinstance(b,(int,float)) else a==b
                assert ok,(view,key,f,a,b)
                checks += 1
    compare('v_annual_metrics', annual, ['product_id','report_year'], [f for f in annual[0] if f not in ('product_id','report_year','data_origin')])
    compare('v_annual_metrics', audit, ['product_id','report_year'], ['comparison_volume','audit_status'])
    compare('v_portfolio',portfolio,['product_id'],[f for f in portfolio[0] if f not in ('product_id','data_origin')])
    compare('v_production_by_unit',totals,['production_unit','report_year'],['production_volume'])
    print(f'{checks}/{checks} SQL compatibility field checks PASS (SQLite, not MySQL).')
    conn.close()
if __name__=='__main__': main()
