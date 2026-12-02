"""Reproducible synthetic portfolio audit and statistical analysis, Python 3.10+."""
import csv
import json
import math
from collections import Counter
from pathlib import Path
from statistics import mean, median, pstdev

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'synthetic'
OUT = ROOT / 'reports' / 'demo'
YEARS = tuple(range(2020,2026))

def read(name):
    with (DATA / name).open(encoding='utf-8', newline='') as f: return list(csv.DictReader(f))

def keyed(rows, value, allowed, positive=False):
    result = {}
    for r in rows:
        k = (r['product_id'], int(r['report_year']))
        v = float(r[value])
        if k not in allowed or k in result or not math.isfinite(v) or v < 0 or (positive and v <= 0):
            raise ValueError(f'Invalid or duplicate {value} at {k}')
        result[k] = v
    return result

def metrics(values):
    if len(values) < 2 or any(v <= 0 for v in values):
        raise ValueError('Positive complete series required for growth metrics')
    yoy = [(b/a-1)*100 for a,b in zip(values,values[1:])]
    return {'cagr_pct': ((values[-1]/values[0])**(1/(len(values)-1))-1)*100,
            'yoy_volatility_pp': pstdev(yoy), 'cv_pct': pstdev(values)/mean(values)*100,
            'overall_growth_pct': (values[-1]/values[0]-1)*100,
            'mean_production': mean(values), 'median_production': median(values)}

def segment(g,v,gt,vt):
    if g >= gt: return 'Growth Priority' if v <= vt else 'Volatile Growth'
    return 'Steady Growth' if v <= vt else 'Review Required'

def write(name, rows):
    if not rows: raise ValueError(f'No rows: {name}')
    with (OUT / name).open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def analyze():
    products = read('products.csv')
    ids = {r['product_id']:r for r in products}
    if not ids or len(ids) != len(products) or len({r['product_name'] for r in products}) != len(products): raise ValueError('Invalid product grain')
    if any(r['production_unit'] not in {'Liter','Kg','Zak'} for r in products): raise ValueError('Unknown unit')
    allowed={(i,y) for i in ids for y in YEARS}
    base=keyed(read('production_baseline.csv'),'production_volume',allowed,positive=True)
    comp=keyed(read('production_comparison.csv'),'production_volume',allowed)
    pr=read('prices.csv')
    if any(r['product_id'] not in ids or r['price_unit'] != ids[r['product_id']]['production_unit'] for r in pr): raise ValueError('Price unit mismatch')
    prices=keyed(pr,'average_price',allowed,positive=True)
    if set(base) != allowed: raise ValueError('Incomplete baseline')
    audit=[]; annual=[]; full={}; short={}
    for i,p in sorted(ids.items()):
        vals=[base[i,y] for y in YEARS]
        full[i]=metrics(vals); short[i]=metrics(vals[:-1])
        for y in YEARS:
            k=(i,y); b=base[k]; c=comp.get(k); price=prices.get(k)
            status='missing_comparison' if c is None else 'match' if b == c else 'value_mismatch'
            audit.append({'product_id':i,'report_year':y,'baseline_volume':b,'comparison_volume':c,'production_unit':p['production_unit'],'audit_status':status,'verification_status':'Synthetic - not applicable'})
            prev=base.get((i,y-1)); pp=prices.get((i,y-1)); p0=prices.get((i,YEARS[0]))
            annual.append({'product_id':i,'product_name':p['product_name'],'report_year':y,'production_unit':p['production_unit'],'production_volume':b,'production_yoy_pct':None if prev is None else (b/prev-1)*100,'production_index':b/vals[0]*100,'average_price':price,'price_yoy_pct':None if price is None or pp is None else (price/pp-1)*100,'price_index':None if price is None or p0 is None else price/p0*100,'audit_status':status,'data_origin':'Synthetic'})
    def threshold(series,field,func=median): return func([v[field] for v in series.values()])
    g=threshold(full,'cagr_pct');v=threshold(full,'yoy_volatility_pp');cv=threshold(full,'cv_pct')
    gm=threshold(full,'cagr_pct',mean);vm=threshold(full,'yoy_volatility_pp',mean)
    gs=threshold(short,'cagr_pct');vs=threshold(short,'yoy_volatility_pp')
    summary=[]
    for i,p in sorted(ids.items()):
        f=full[i];s=short[i];a=f['cagr_pct'];b=f['yoy_volatility_pp']
        main=segment(a,b,g,v)
        other=[segment(a,f['cv_pct'],g,cv),segment(a,b,gm,vm),segment(s['cagr_pct'],s['yoy_volatility_pp'],g,v),segment(s['cagr_pct'],s['yoy_volatility_pp'],gs,vs)]
        count=sum(x==main for x in other)
        summary.append({'product_id':i,'product_name':p['product_name'],'production_unit':p['production_unit'],**f,'cagr_2020_2024_pct':s['cagr_pct'],'volatility_2020_2024_pp':s['yoy_volatility_pp'],'cagr_threshold_pct':g,'volatility_threshold_pp':v,'portfolio_segment':main,'cv_based_segment':other[0],'mean_based_segment':other[1],'fixed_threshold_segment':other[2],'recalculated_threshold_segment':other[3],'consistent_scenarios':count,'segment_agreement_pct':count/4*100,'price_years':sum((i,y) in prices for y in YEARS),'data_origin':'Synthetic'})
    summary.sort(key=lambda r:(-r['cagr_pct'],r['product_id']))
    counts=Counter(r['audit_status'] for r in audit); segs=Counter(r['portfolio_segment'] for r in summary)
    kpis={'data_origin':'Synthetic demonstration only','products':len(ids),'production_rows':len(base),'comparison_rows':len(comp),'price_rows':len(prices),'price_coverage_pct':sum(r['price_years']>0 for r in summary)/len(ids)*100,'audit_status_counts':dict(sorted(counts.items())),'audit_issue_rate_pct':(len(audit)-counts['match'])/len(audit)*100,'segment_counts':dict(sorted(segs.items())),'consistent_scenarios':sum(r['consistent_scenarios'] for r in summary),'scenario_comparisons':len(ids)*4,'portfolio_agreement_pct':sum(r['consistent_scenarios'] for r in summary)/(len(ids)*4)*100,'thresholds':{'median_cagr_pct':g,'median_yoy_volatility_pp':v,'median_cv_pct':cv,'mean_cagr_pct':gm,'mean_yoy_volatility_pp':vm,'short_median_cagr_pct':gs,'short_median_volatility_pp':vs}}
    unit_totals=[{'production_unit':u,'report_year':y,'production_volume':sum(base[i,y] for i,p in ids.items() if p['production_unit']==u)} for u in sorted({p['production_unit'] for p in products}) for y in YEARS]
    return audit,annual,summary,unit_totals,kpis

def main():
    OUT.mkdir(parents=True,exist_ok=True)
    audit,annual,summary,totals,kpis=analyze()
    for name,rows in [('audit_results.csv',audit),('annual_metrics.csv',annual),('portfolio_segmentation.csv',summary),('production_by_unit.csv',totals)]: write(name,rows)
    (OUT/'demo_summary.json').write_text(json.dumps(kpis,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(kpis,indent=2))
if __name__=='__main__': main()
