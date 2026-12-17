--CREATE DATABASE GamingGold;
--go

USE GamingGold;
GO

DROP TABLE IF EXISTS fact_deals;
DROP TABLE IF EXISTS game_genre;
DROP TABLE IF EXISTS game_category;
DROP TABLE IF EXISTS dim_game;
DROP TABLE IF EXISTS dim_date;
DROP TABLE IF EXISTS dim_genre;
DROP TABLE IF EXISTS dim_category;
GO

CREATE TABLE dim_game (
    game_key INT PRIMARY KEY,
    steam_app_id VARCHAR(50) NOT NULL UNIQUE,
    name NVARCHAR(255) NOT NULL,
    release_date DATE NULL,
    positive INT NULL,
    negative INT NULL,
    estimated_owners VARCHAR(50) NULL,
    avg_playtime_forever INT NULL,
    median_playtime_forever INT NULL,
    peak_ccu INT NULL,
    dlc_count INT NULL,
    achievements INT NULL,
    windows BIT NULL,
    mac BIT NULL,
    linux BIT NULL,
    genre NVARCHAR(500) NULL,
    is_indie BIT NULL,
    is_adventure BIT NULL,
    is_action BIT NULL,
    is_simulation BIT NULL,
    is_rpg BIT NULL,
    is_strategy BIT NULL,
    is_early_access BIT NULL,
    categorie NVARCHAR(1000) NULL,
    is_singleplayer BIT NULL,
    is_multiplayer BIT NULL,
    has_coop BIT NULL
);
GO

CREATE TABLE dim_date (
    date_key INT PRIMARY KEY,
    full_date DATE NOT NULL UNIQUE,
    year INT NOT NULL,
    quarter INT NOT NULL,
    month INT NOT NULL,
    month_name VARCHAR(20) NOT NULL,
    day_of_week VARCHAR(20) NOT NULL
);
GO

CREATE TABLE dim_genre (
    genre_key INT PRIMARY KEY,
    genre NVARCHAR(50) NOT NULL UNIQUE
);
GO

CREATE TABLE dim_category (
    category_key INT PRIMARY KEY,
    category NVARCHAR(50) NOT NULL UNIQUE
);
GO

CREATE TABLE game_genre (
    genre_key INT NOT NULL,
    game_key INT NOT NULL,
    CONSTRAINT PK_game_genre PRIMARY KEY (genre_key, game_key),
    CONSTRAINT FK_game_genre_genre FOREIGN KEY (genre_key) REFERENCES dim_genre(genre_key),
    CONSTRAINT FK_game_genre_game FOREIGN KEY (game_key) REFERENCES dim_game(game_key)
);
GO

CREATE TABLE game_category (
    category_key INT NOT NULL,
    game_key INT NOT NULL,
    CONSTRAINT PK_game_category PRIMARY KEY (category_key, game_key),
    CONSTRAINT FK_game_category_category FOREIGN KEY (category_key) REFERENCES dim_category(category_key),
    CONSTRAINT FK_game_category_game FOREIGN KEY (game_key) REFERENCES dim_game(game_key)
);
GO

CREATE TABLE fact_deals (
    deal_key INT PRIMARY KEY,
    game_key INT NOT NULL,
    date_key INT NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    sale_price DECIMAL(10, 2) NOT NULL,
    savings_amount DECIMAL(10, 2) NULL,
    savings_pct DECIMAL(5, 2) NULL,
    is_on_sale BIT NOT NULL,
    steam_rating_percent INT NULL,
    steam_rating_count INT NULL,
    last_change_dt DATETIME2 NULL,

    CONSTRAINT FK_fact_deals_game FOREIGN KEY (game_key) REFERENCES dim_game(game_key),
    CONSTRAINT FK_fact_deals_date FOREIGN KEY (date_key) REFERENCES dim_date(date_key)
);
GO


-- Test

SELECT 
    (SELECT COUNT(*) FROM fact_deals) AS total_deals,
    (SELECT COUNT(*) FROM dim_game) AS total_games,
    (SELECT COUNT(*) FROM dim_date) AS total_dates;

SELECT 
    g.is_indie,
    COUNT(f.deal_key) AS deal_count,
    ROUND(AVG(f.price), 2) AS avg_price,
    ROUND(AVG(f.sale_price), 2) AS avg_sale_price,
    ROUND(AVG(f.savings_pct), 2) AS avg_discount_pct
FROM fact_deals f
JOIN dim_game g ON f.game_key = g.game_key
GROUP BY g.is_indie;


