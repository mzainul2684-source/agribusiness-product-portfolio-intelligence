USE agribusiness_demo;
CREATE OR REPLACE VIEW v_annual_metrics AS
SELECT b.product_id, p.product_name, b.report_year, p.production_unit,
 b.production_volume, (b.production_volume / NULLIF(prev.production_volume,0)-1)*100.0 AS production_yoy_pct,
 b.production_volume / NULLIF(b0.production_volume,0)*100.0 AS production_index,
 pr.average_price, (pr.average_price / NULLIF(pp.average_price,0)-1)*100.0 AS price_yoy_pct,
 pr.average_price / NULLIF(p0.average_price,0)*100.0 AS price_index,
 c.production_volume AS comparison_volume,
 CASE WHEN c.product_id IS NULL THEN 'missing_comparison'
 WHEN c.production_volume=b.production_volume THEN 'match' ELSE 'value_mismatch' END AS audit_status
FROM demo_production b JOIN demo_products p ON p.product_id=b.product_id
LEFT JOIN demo_production prev ON prev.product_id=b.product_id AND prev.report_year=b.report_year-1
LEFT JOIN demo_production b0 ON b0.product_id=b.product_id AND b0.report_year=2020
LEFT JOIN demo_comparison c ON c.product_id=b.product_id AND c.report_year=b.report_year
LEFT JOIN demo_prices pr ON pr.product_id=b.product_id AND pr.report_year=b.report_year
LEFT JOIN demo_prices pp ON pp.product_id=b.product_id AND pp.report_year=b.report_year-1
LEFT JOIN demo_prices p0 ON p0.product_id=b.product_id AND p0.report_year=2020;

CREATE OR REPLACE VIEW v_period_metrics AS
WITH period_rows AS (
 SELECT a.*, 2025 AS end_year FROM v_annual_metrics a WHERE report_year BETWEEN 2020 AND 2025
 UNION ALL
 SELECT a.*, 2024 AS end_year FROM v_annual_metrics a WHERE report_year BETWEEN 2020 AND 2024
), ranked AS (
 SELECT r.*, ROW_NUMBER() OVER(PARTITION BY product_id,end_year ORDER BY production_volume,report_year) AS rn,
 COUNT(*) OVER(PARTITION BY product_id,end_year) AS n FROM period_rows r
)
SELECT product_id,end_year,
 (POWER(MAX(CASE WHEN report_year=end_year THEN production_volume END)/NULLIF(MAX(CASE WHEN report_year=2020 THEN production_volume END),0),1.0/(end_year-2020))-1)*100.0 AS cagr_pct,
 STDDEV_POP(production_yoy_pct) AS yoy_volatility_pp,
 STDDEV_POP(production_volume)/NULLIF(AVG(production_volume),0)*100.0 AS cv_pct,
 (MAX(CASE WHEN report_year=end_year THEN production_volume END)/NULLIF(MAX(CASE WHEN report_year=2020 THEN production_volume END),0)-1)*100.0 AS overall_growth_pct,
 AVG(production_volume) AS mean_production,
 AVG(CASE WHEN rn IN (FLOOR((n+1)/2.0),FLOOR((n+2)/2.0)) THEN production_volume END) AS median_production
FROM ranked GROUP BY product_id,end_year HAVING COUNT(*)=end_year-2020+1;

CREATE OR REPLACE VIEW v_thresholds AS
WITH ranked AS (
 SELECT m.*,
 ROW_NUMBER() OVER(PARTITION BY end_year ORDER BY cagr_pct,product_id) AS rg,
 ROW_NUMBER() OVER(PARTITION BY end_year ORDER BY yoy_volatility_pp,product_id) AS rv,
 ROW_NUMBER() OVER(PARTITION BY end_year ORDER BY cv_pct,product_id) AS rc,
 COUNT(*) OVER(PARTITION BY end_year) AS n FROM v_period_metrics m
)
SELECT end_year,
 AVG(CASE WHEN rg IN (FLOOR((n+1)/2.0),FLOOR((n+2)/2.0)) THEN cagr_pct END) AS median_cagr_pct,
 AVG(CASE WHEN rv IN (FLOOR((n+1)/2.0),FLOOR((n+2)/2.0)) THEN yoy_volatility_pp END) AS median_volatility_pp,
 AVG(CASE WHEN rc IN (FLOOR((n+1)/2.0),FLOOR((n+2)/2.0)) THEN cv_pct END) AS median_cv_pct,
 AVG(cagr_pct) AS mean_cagr_pct, AVG(yoy_volatility_pp) AS mean_volatility_pp
FROM ranked GROUP BY end_year;

CREATE OR REPLACE VIEW v_scenario_segments AS
WITH inputs AS (
 SELECT f.product_id, f.cagr_pct AS g, f.yoy_volatility_pp AS v, t.median_cagr_pct AS gt, t.median_volatility_pp AS vt, 'main' AS scenario
 FROM v_period_metrics f JOIN v_thresholds t ON t.end_year=2025 WHERE f.end_year=2025
 UNION ALL SELECT f.product_id,f.cagr_pct,f.cv_pct,t.median_cagr_pct,t.median_cv_pct,'cv'
 FROM v_period_metrics f JOIN v_thresholds t ON t.end_year=2025 WHERE f.end_year=2025
 UNION ALL SELECT f.product_id,f.cagr_pct,f.yoy_volatility_pp,t.mean_cagr_pct,t.mean_volatility_pp,'mean'
 FROM v_period_metrics f JOIN v_thresholds t ON t.end_year=2025 WHERE f.end_year=2025
 UNION ALL SELECT f.product_id,f.cagr_pct,f.yoy_volatility_pp,t.median_cagr_pct,t.median_volatility_pp,'fixed'
 FROM v_period_metrics f JOIN v_thresholds t ON t.end_year=2025 WHERE f.end_year=2024
 UNION ALL SELECT f.product_id,f.cagr_pct,f.yoy_volatility_pp,t.median_cagr_pct,t.median_volatility_pp,'recalculated'
 FROM v_period_metrics f JOIN v_thresholds t ON t.end_year=2024 WHERE f.end_year=2024
)
SELECT product_id,scenario, CASE WHEN g>=gt AND v<=vt THEN 'Growth Priority'
 WHEN g>=gt THEN 'Volatile Growth' WHEN v<=vt THEN 'Steady Growth' ELSE 'Review Required' END AS segment
FROM inputs;

CREATE OR REPLACE VIEW v_portfolio AS
WITH segments AS (
 SELECT product_id, MAX(CASE WHEN scenario='main' THEN segment END) AS portfolio_segment,
 MAX(CASE WHEN scenario='cv' THEN segment END) AS cv_based_segment,
 MAX(CASE WHEN scenario='mean' THEN segment END) AS mean_based_segment,
 MAX(CASE WHEN scenario='fixed' THEN segment END) AS fixed_threshold_segment,
 MAX(CASE WHEN scenario='recalculated' THEN segment END) AS recalculated_threshold_segment
 FROM v_scenario_segments GROUP BY product_id
), agreements AS (
 SELECT s.*, (CASE WHEN portfolio_segment=cv_based_segment THEN 1 ELSE 0 END
 + CASE WHEN portfolio_segment=mean_based_segment THEN 1 ELSE 0 END
 + CASE WHEN portfolio_segment=fixed_threshold_segment THEN 1 ELSE 0 END
 + CASE WHEN portfolio_segment=recalculated_threshold_segment THEN 1 ELSE 0 END) AS consistent_scenarios FROM segments s
)
SELECT p.product_id,p.product_name,p.production_unit,f.cagr_pct,f.yoy_volatility_pp,f.cv_pct,f.overall_growth_pct,f.mean_production,f.median_production,
 sh.cagr_pct AS cagr_2020_2024_pct,sh.yoy_volatility_pp AS volatility_2020_2024_pp,t.median_cagr_pct AS cagr_threshold_pct,t.median_volatility_pp AS volatility_threshold_pp,
 a.portfolio_segment,a.cv_based_segment,a.mean_based_segment,a.fixed_threshold_segment,a.recalculated_threshold_segment,a.consistent_scenarios,
 a.consistent_scenarios*25.0 AS segment_agreement_pct,(SELECT COUNT(*) FROM demo_prices pr WHERE pr.product_id=p.product_id) AS price_years
FROM demo_products p JOIN v_period_metrics f ON f.product_id=p.product_id AND f.end_year=2025
JOIN v_period_metrics sh ON sh.product_id=p.product_id AND sh.end_year=2024
JOIN v_thresholds t ON t.end_year=2025 JOIN agreements a ON a.product_id=p.product_id;

CREATE OR REPLACE VIEW v_production_by_unit AS
SELECT production_unit,report_year,SUM(production_volume) AS production_volume
FROM v_annual_metrics GROUP BY production_unit,report_year;
