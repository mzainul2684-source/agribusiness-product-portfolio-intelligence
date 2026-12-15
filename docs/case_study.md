# Real-world case study

## Context and objective

This case concerns the VINIX7 Project Berdampak agribusiness workstream in Cangkringan. The objective is to turn historical production records into reliable descriptive insights for product portfolio decisions. The original source reviewed for this public summary is a partner-provided spreadsheet containing two production recap tables, an average-price table and marketing-area information. The source workbook is retained privately.

## Data quality and exploratory findings

| Original-source observation | Interpretation | Recommended action |
|---|---|---|
| The main production table contains annual values across the observed products. The comparison table has blanks for some product-year combinations. | A missing comparison value does not imply zero production. | Preserve nulls and distinguish missing comparisons from mismatched records. |
| Some populated comparison values differ from the corresponding main-table values. | Neither table can be declared factually correct solely because it is more complete. | Confirm source ownership, reporting dates and corrections with the partner before establishing a trusted baseline. |
| Every observed product has a higher final-year production value than its first-year value. Some series have interim declines. | Positive long-run change does not imply consistent annual growth. | Assess CAGR alongside YoY volatility and investigate capacity and demand drivers. |
| Average-price coverage is incomplete across products. | Comparable production trends can be evaluated, but complete price-based comparisons cannot. | Improve price recording and join sales quantities and cost data before financial prioritization. |
| Physical production units differ between products. | A single summed volume across unlike units is not meaningful. | Aggregate within units and use dimensionless indicators for cross-product screening. |

These are qualitative observations checked against the original workbook, not invented synthetic results. Product identities, exact values, dates of discrepancies, rankings and commercially sensitive metrics are intentionally omitted. The original workbook has not been independently audited for factual accuracy.

## Portfolio decision framework

Use CAGR to summarize long-run growth and standard deviation of YoY growth to describe historical variability. Compare products relative to the observed portfolio and run alternative metric/threshold/time-window scenarios. A high-growth, low-volatility segment is a candidate for further review, not automatic evidence of profitability or a recommendation to invest.

Before any expansion decision, obtain sales demand, inventory movements, contribution margins, capacity constraints and market information. No product-specific recommendation or measured business outcome is asserted in this public summary.

## BI reporting design

The intended reporting views are executive overview, product performance, portfolio strategy and data quality. The [public preview](../assets/demo_preview.svg) uses fictional data and is not an original Power BI screenshot. The [BI documentation](../dashboard/README.md) describes the reproducible design. An original dashboard export is not included pending source inspection and publication clearance.

## Evidence and reproducibility

The program proposal describes the Data Analyst workstream. The implementation letter records a commitment to apply student work, not proof that this particular dashboard was deployed. Original documents are not uploaded. The [synthetic technical example](reproducibility.md) allows reviewers to inspect the methodology, code and test documentation without accessing internal records. Its numerical results are unrelated to the original case.
