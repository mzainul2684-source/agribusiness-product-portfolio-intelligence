-- SYNTHETIC DEMONSTRATION ONLY. Run once in a fresh schema.
-- If the schema already exists, stop and inspect it. No DROP or DELETE.
CREATE DATABASE agribusiness_demo;
USE agribusiness_demo;
CREATE TABLE demo_products (
 product_id VARCHAR(8) PRIMARY KEY,
 product_name VARCHAR(80) NOT NULL UNIQUE,
 production_unit VARCHAR(12) NOT NULL CHECK (production_unit IN ('Liter','Kg','Zak'))
);
CREATE TABLE demo_years (report_year INT PRIMARY KEY);
CREATE TABLE demo_production (
 product_id VARCHAR(8) NOT NULL, report_year INT NOT NULL,
 production_volume DOUBLE NOT NULL CHECK (production_volume > 0),
 PRIMARY KEY (product_id,report_year),
 FOREIGN KEY (product_id) REFERENCES demo_products(product_id),
 FOREIGN KEY (report_year) REFERENCES demo_years(report_year)
);
CREATE TABLE demo_comparison (
 product_id VARCHAR(8) NOT NULL, report_year INT NOT NULL,
 production_volume DOUBLE NOT NULL CHECK (production_volume >= 0),
 PRIMARY KEY (product_id,report_year),
 FOREIGN KEY (product_id) REFERENCES demo_products(product_id),
 FOREIGN KEY (report_year) REFERENCES demo_years(report_year)
);
CREATE TABLE demo_prices (
 product_id VARCHAR(8) NOT NULL, report_year INT NOT NULL,
 average_price DOUBLE NOT NULL CHECK (average_price > 0), price_unit VARCHAR(12) NOT NULL,
 PRIMARY KEY (product_id,report_year),
 FOREIGN KEY (product_id) REFERENCES demo_products(product_id),
 FOREIGN KEY (report_year) REFERENCES demo_years(report_year)
);
