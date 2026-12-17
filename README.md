# Steam & CheapShark – Data Engineering Mini Project

## Project Overview

The goal of this project is to build an end-to-end data engineering pipeline that combines Steam game metadata with pricing and deal information from CheapShark.

The project follows the Medallion architecture, transforming raw source data into cleaned, validated and analytics-ready data for reporting and visualization in Power BI.

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/JoonaBrights/miniproject_2.git
cd miniproject_2
```

### 2. Install Dependencies

```bash
pip install pandas requests pyarrow sqlalchemy pyodbc
```

### 3. Bronze Layer

The repository includes existing source datasets in the `01_bronze/` directory.

For demonstration purposes, these datasets can be used without retrieving new data from the CheapShark API.

To retrieve fresh CheapShark data, run `load_cheapshark.ipynb`.

### 4. Silver Layer

Run the following notebooks in order:

1. `genre&category_split.ipynb`
2. `data_cleaning_scripts/silver.ipynb`

The processed datasets are saved in the `02_silver/` directory in Parquet format.

### 5. Gold Layer

1. Run `03_gold/Create_Gold.ipynb` to generate the dimension and fact datasets.
2. Create the `GamingGold` database in SQL Server if it does not already exist.
3. Execute `03_gold/SQL Star schema create.sql` in SSMS.
4. Configure the SQL Server connection in `03_gold/upload_gold_sql.ipynb`.
5. Run `03_gold/upload_gold_sql.ipynb` to load the Gold datasets into SQL Server.

The following tables are created and populated:

- `dim_game`
- `dim_date`
- `fact_deals`

### 6. Power BI

TODO: Add the final Power BI report location, database connection and refresh instructions.

### 7. RESET THE DB
run in sql
USE GamingGold;

BEGIN TRANSACTION;

DELETE FROM fact_deals;
DELETE FROM game_genre;
DELETE FROM game_category;

DELETE FROM dim_game;
DELETE FROM dim_date;
DELETE FROM dim_genre;
DELETE FROM dim_category;

COMMIT TRANSACTION;
## Project Contributors

Team members:
Joona Iivanainen
Anne Sophie Ganguillet
Hümeyra Ertugrul