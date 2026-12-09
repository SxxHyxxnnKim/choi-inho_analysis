-- Situational hitting schema extension (MySQL 8)
-- Reads foreign-key column types from the existing parent table.
USE baseball_analysis;

SELECT COLUMN_TYPE INTO @player_id_type
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'season_stats'
  AND COLUMN_NAME = 'player_id';

SELECT COLUMN_TYPE INTO @season_type
FROM information_schema.COLUMNS
WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'season_stats'
  AND COLUMN_NAME = 'season';

SELECT @player_id_type AS player_id_type, @season_type AS season_type;

-- pitcher_type_stats
SET @ddl = CONCAT(
    'CREATE TABLE IF NOT EXISTS pitcher_type_stats (
    player_id ', @player_id_type, ' NOT NULL,
    season ', @season_type, ' NOT NULL,
    pitcher_type VARCHAR(20) NOT NULL,
    `avg` DECIMAL(5,3),
    ab INT NOT NULL,
    hits INT NOT NULL,
    doubles INT NOT NULL,
    triples INT NOT NULL,
    home_runs INT NOT NULL,
    rbi INT NOT NULL,
    walks INT NOT NULL,
    hbp INT NOT NULL,
    strikeouts INT NOT NULL,
    gdp INT NOT NULL,
    singles INT NOT NULL,
    total_bases INT NOT NULL,
    slg DECIMAL(5,3),
    iso DECIMAL(5,3),
    bb_k DECIMAL(10,3),
    PRIMARY KEY (player_id, season, pitcher_type),
    FOREIGN KEY (player_id, season)
        REFERENCES season_stats(player_id, season)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci');
PREPARE stmt FROM @ddl;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- ball_count_stats
SET @ddl = CONCAT(
    'CREATE TABLE IF NOT EXISTS ball_count_stats (
    player_id ', @player_id_type, ' NOT NULL,
    season ', @season_type, ' NOT NULL,
    ball_count VARCHAR(5) NOT NULL,
    `avg` DECIMAL(5,3),
    ab INT NOT NULL,
    hits INT NOT NULL,
    doubles INT NOT NULL,
    triples INT NOT NULL,
    home_runs INT NOT NULL,
    rbi INT NOT NULL,
    walks INT NOT NULL,
    hbp INT NOT NULL,
    strikeouts INT NOT NULL,
    gdp INT NOT NULL,
    singles INT NOT NULL,
    total_bases INT NOT NULL,
    slg DECIMAL(5,3),
    iso DECIMAL(5,3),
    bb_k DECIMAL(10,3),
    balls TINYINT NOT NULL,
    strikes TINYINT NOT NULL,
    is_two_strike BOOLEAN NOT NULL,
    count_type VARCHAR(20) NOT NULL,
    PRIMARY KEY (player_id, season, ball_count),
    FOREIGN KEY (player_id, season)
        REFERENCES season_stats(player_id, season)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci');
PREPARE stmt FROM @ddl;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

-- base_situation_stats
SET @ddl = CONCAT(
    'CREATE TABLE IF NOT EXISTS base_situation_stats (
    player_id ', @player_id_type, ' NOT NULL,
    season ', @season_type, ' NOT NULL,
    base_situation VARCHAR(20) NOT NULL,
    `avg` DECIMAL(5,3),
    ab INT NOT NULL,
    hits INT NOT NULL,
    doubles INT NOT NULL,
    triples INT NOT NULL,
    home_runs INT NOT NULL,
    rbi INT NOT NULL,
    walks INT NOT NULL,
    hbp INT NOT NULL,
    strikeouts INT NOT NULL,
    gdp INT NOT NULL,
    singles INT NOT NULL,
    total_bases INT NOT NULL,
    slg DECIMAL(5,3),
    iso DECIMAL(5,3),
    bb_k DECIMAL(10,3),
    is_aggregate BOOLEAN NOT NULL,
    PRIMARY KEY (player_id, season, base_situation),
    FOREIGN KEY (player_id, season)
        REFERENCES season_stats(player_id, season)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci');
PREPARE stmt FROM @ddl;
EXECUTE stmt;
DEALLOCATE PREPARE stmt;

SHOW TABLES;
SHOW CREATE TABLE pitcher_type_stats;
SHOW CREATE TABLE ball_count_stats;
SHOW CREATE TABLE base_situation_stats;
