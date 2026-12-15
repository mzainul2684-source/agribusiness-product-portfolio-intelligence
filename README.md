# Agribusiness Product Portfolio Intelligence

**Real-world data analytics case study | VINIX7 Independent Study | Python · SQL · Power BI**

A business analytics project addressing historical production performance, data quality and product portfolio prioritization for an agribusiness partner in Cangkringan, Yogyakarta. The original project uses operational records from the partner. This public repository presents the analytical approach and non-numeric case findings, together with an independently generated synthetic dataset for reproducibility.

[Case study and business recommendations](docs/case_study.md) · [Reproducible code example](docs/reproducibility.md) · [BI design](dashboard/README.md)

## Business problem

The partner's historical records are spread across spreadsheet tables. Before using these records to support product development decisions, management needs consistent production data, an understanding of growth and volatility, and a clear picture of information gaps.

## Analytical workflow

![Analytical workflow](assets/workflow.svg)

1. Restructure annual production and price tables into product-year observations.
2. Audit missing values, reconcile comparison records and standardize product identifiers and units.
3. Explore historical growth and volatility using YoY growth, CAGR and descriptive statistics.
4. Screen product portfolios using relative growth and volatility, with sensitivity checks.
5. Translate findings into decision-support recommendations and a BI reporting design.

## Findings from the original case

The following qualitative findings were checked against the original partner workbook. Exact production volumes, prices, product-level rankings and internal discrepancies are withheld.

| Finding | Business implication |
|---|---|
| Production records show higher end-period than start-period volumes across the observed products. | Investigate whether growth is supported by demand, capacity and margins before expanding. |
| Some product histories contain year-to-year declines despite longer-term growth. | Use volatility alongside growth rather than ranking products on growth alone. |
| Comparison tables contain both missing entries and conflicting values. | Establish an authoritative data source and resolve discrepancies before operational decisions. |
| Historical price information is incomplete for some products. | Avoid treating missing prices as zero or estimating revenue from production alone. |
| Products are recorded in different physical units. | Compare within compatible units or use dimensionless growth indicators. |

See the [case study](docs/case_study.md) for evidence boundaries, interpretation and recommendations. These findings are not claims of realized financial impact.

## Business intelligence

The reporting design covers executive overview, product performance, portfolio strategy and data quality. The original Power BI file and screenshots are not included in this public release because their contents have not been cleared for publication.

![Synthetic-data visualization preview](assets/demo_preview.svg)

*The preview above is a static visualization generated from fictional data. It illustrates the analytical presentation, not the original Power BI dashboard or real partner results.*

## Explore the implementation

| Component | Location |
|---|---|
| Data audit, EDA, portfolio segmentation | [notebooks/](notebooks/) |
| Python pipeline and tests | [scripts/](scripts/) |
| SQL schema, views and analysis | [sql/](sql/) |
| Data model | [ERD](assets/erd.svg) |
| Methods and metric definitions | [Methodology](docs/methodology.md) |
| Synthetic example and recorded validation results | [Reproducibility guide](docs/reproducibility.md) |

Run the public example with Python 3.10+ from the repository root:

```bash
python scripts/generate_demo_data.py
python scripts/run_demo.py
python scripts/test_demo.py
python scripts/test_sql_demo.py
```

The notebooks are optional and require Jupyter and ipykernel. SQL compatibility tests use SQLite, while MySQL setup is documented separately. The public example is not a reproduction of the partner's exact numerical results.

## Data governance and limitations

- Original partner workbooks, internal reports, exact values, credentials and embedded BI datasets are not distributed.
- Public CSVs, generated metrics and SVG preview are synthetic. They must not be interpreted as partner performance.
- Production does not equal sales. Price information alone does not establish revenue or profitability.
- A short annual time series supports descriptive screening rather than causal inference or reliable forecasting.
- No claim is made that the original dashboard has been deployed or that recommendations have produced measured business impact.
- Public Power BI screenshots or interactive reports require a disclosure review and partner clearance before release.

## Project context

VINIX7 Independent Study, Project Berdampak, Cangkringan, Yogyakarta. The program proposal identifies data cleaning, exploratory data analysis, visualization and analytical reporting as the Data Analyst workstream. The public repository separates the real business case from the synthetic technical example to protect partner information.
