USE agribusiness_demo;
-- All outputs refer to fictional demonstration data.
SELECT audit_status, COUNT(*) AS observations FROM v_annual_metrics GROUP BY audit_status;
SELECT product_name, SUM(CASE WHEN audit_status <> 'match' THEN 1 ELSE 0 END) AS audit_issues,
 100.0*SUM(CASE WHEN audit_status <> 'match' THEN 1 ELSE 0 END)/COUNT(*) AS issue_rate_pct
 FROM v_annual_metrics GROUP BY product_name ORDER BY product_name;
SELECT * FROM v_production_by_unit ORDER BY production_unit,report_year;
SELECT product_name,report_year,production_volume,production_yoy_pct,average_price,price_yoy_pct FROM v_annual_metrics ORDER BY product_name,report_year;
SELECT * FROM v_thresholds ORDER BY end_year;
SELECT * FROM v_portfolio ORDER BY cagr_pct DESC,product_id;
SELECT portfolio_segment,COUNT(*) AS products FROM v_portfolio GROUP BY portfolio_segment;
