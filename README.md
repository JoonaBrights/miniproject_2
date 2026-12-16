# Steam & CheapShark – Data Engineering Mini Project

## Project Overview

The goal of this project is to build an end-to-end data engineering pipeline that combines Steam game metadata with pricing and deal information from CheapShark.

The project follows the Medallion architecture, transforming raw source data into cleaned, validated and analytics-ready data for reporting and visualization in Power BI.

## Data Sources

### Steam Games Dataset

Game metadata, including:

- Game names and release dates
- Genres and categories
- Player statistics and estimated owners
- Reviews and achievements
- Supported operating systems

Source: https://github.com/torpadeka/steam-games-dataset

### CheapShark API

Game pricing and deal information, including:

- Normal prices and sale prices
- Store and deal information
- Steam rating percentages and review counts
- Deal update timestamps

Source: https://apidocs.cheapshark.com/

## Technologies

- Python
- Pandas
- Jupyter Notebook
- JSON and CSV
- Apache Parquet
- Microsoft SQL Server
- Power BI
- Git and GitHub
- Trello

## Medallion Architecture

### Bronze Layer – Raw Data & Profiling

- Data ingestion from Steam and CheapShark.
- Storage of raw datasets in JSON and CSV formats.
- Source data profiling and comparison.
- Identification of data quality issues.

The profiling results are used to define cleaning, transformation and validation rules for the Silver layer.

### Silver Layer – Cleaned & Validated Data

- Data cleaning and standardization.
- Data quality checks and validation.
- Genre and category extraction.
- Data enrichment with selected genre and category boolean columns.
- Storage of processed datasets in Parquet format.

### Gold Layer – Analytics-Ready Data

- Integration of the processed datasets.
- Dimensional data modeling using a star schema.
- Creation of fact and dimension tables in SQL Server.
- Preparation of data for Power BI reporting and visualization.

TODO: Confirm the final Gold layer implementation.

## Repository Structure

TODO: Document the final repository structure and the purpose of each directory.

## Prerequisites

TODO: List the required software, Python libraries, database connections and configuration settings.

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/JoonaBrights/miniproject_2.git
cd miniproject_2
```

### 2. Install Dependencies

TODO: Provide instructions for installing the required Python libraries.

### 3. Bronze Layer

TODO: Provide instructions for retrieving and storing the source data.

### 4. Silver Layer

TODO: Provide instructions for running the Silver pipeline and generating the processed Parquet files.

### 5. Gold Layer

TODO: Provide instructions for creating and loading the SQL Server data warehouse.

### 6. Power BI

TODO: Provide instructions for connecting Power BI to the data warehouse and opening the report.

## Project Contributors

Team members:
Joona Iivanainen
Anne Sophie Ganguillet
Hümeyra Ertugrul