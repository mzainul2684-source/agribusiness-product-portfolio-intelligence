USE agribusiness_demo;
-- Expected results for the committed synthetic fixture. Not the private project's validation.
SELECT 'products' AS test_name,COUNT(*) AS actual,6 AS expected FROM demo_products
UNION ALL SELECT 'baseline',COUNT(*),36 FROM demo_production
UNION ALL SELECT 'comparison',COUNT(*),31 FROM demo_comparison
UNION ALL SELECT 'prices',COUNT(*),27 FROM demo_prices
UNION ALL SELECT 'match',COUNT(*),24 FROM v_annual_metrics WHERE audit_status='match'
UNION ALL SELECT 'missing',COUNT(*),5 FROM v_annual_metrics WHERE audit_status='missing_comparison'
UNION ALL SELECT 'mismatch',COUNT(*),7 FROM v_annual_metrics WHERE audit_status='value_mismatch'
UNION ALL SELECT 'products with prices',COUNT(*),5 FROM v_portfolio WHERE price_years>0
UNION ALL SELECT 'portfolio rows',COUNT(*),6 FROM v_portfolio
UNION ALL SELECT 'scenario rows',COUNT(*),30 FROM v_scenario_segments
UNION ALL SELECT 'consistent scenarios',SUM(consistent_scenarios),18 FROM v_portfolio
UNION ALL SELECT 'growth priority',COUNT(*),2 FROM v_portfolio WHERE portfolio_segment='Growth Priority'
UNION ALL SELECT 'volatile growth',COUNT(*),1 FROM v_portfolio WHERE portfolio_segment='Volatile Growth'
UNION ALL SELECT 'steady growth',COUNT(*),1 FROM v_portfolio WHERE portfolio_segment='Steady Growth'
UNION ALL SELECT 'review required',COUNT(*),2 FROM v_portfolio WHERE portfolio_segment='Review Required'
UNION ALL SELECT 'invalid price unit',COUNT(*),0 FROM demo_prices pr JOIN demo_products p ON p.product_id=pr.product_id WHERE pr.price_unit<>p.production_unit;
SELECT ROUND(median_cagr_pct,2) AS median_cagr_pct,ROUND(median_volatility_pp,2) AS median_volatility_pp FROM v_thresholds WHERE end_year=2025;
SELECT product_id,ROUND(cagr_pct,2) AS cagr_pct,ROUND(yoy_volatility_pp,2) AS volatility_pp,portfolio_segment,segment_agreement_pct FROM v_portfolio ORDER BY cagr_pct DESC;
