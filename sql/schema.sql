
-- 1. Player Information

CREATE TABLE IF NOT EXISTS players (
    player_id INT PRIMARY KEY,
    player_name VARCHAR(30) NOT NULL,
    team VARCHAR(30) NOT NULL,
    position VARCHAR(20)
);

-- 2. Season Statistics

CREATE TABLE IF NOT EXISTS season_stats (
    player_id INT NOT NULL,
    season SMALLINT NOT NULL,
    team VARCHAR(30) NOT NULL,

    games INT,
    pa INT,
    ab INT,
    runs INT,
    hits INT,
    doubles INT,
    triples INT,
    home_runs INT,
    total_bases INT,
    rbi INT,
    stolen_bases INT,
    caught_stealing INT,
    walks INT,
    sf INT NOT NULL,
    hbp INT,
    strikeouts INT,
    gdp INT,
    errors INT,

    avg DECIMAL(7,6),
    obp DECIMAL(7,6),
    slg DECIMAL(7,6),
    ops DECIMAL(7,6),
    iso DECIMAL(7,6),
    babip DECIMAL(6, 5) NOT NULL,
    bb_pct DECIMAL(9,6),
    k_pct DECIMAL(9,6),
    bb_k DECIMAL(10,6),

    PRIMARY KEY (player_id, season),

    FOREIGN KEY (player_id)
        REFERENCES players(player_id)
);

-- 3. Game Logs

CREATE TABLE IF NOT EXISTS game_logs (
    player_id INT NOT NULL,
    season SMALLINT NOT NULL,
    game_number INT NOT NULL,
    game_date DATE NOT NULL,
    opponent VARCHAR(30) NOT NULL,

    pa INT,
    ab INT,
    runs INT,
    hits INT,
    singles INT,
    doubles INT,
    triples INT,
    home_runs INT,
    rbi INT,
    stolen_bases INT,
    caught_stealing INT,
    walks INT,
    hbp INT,
    strikeouts INT,
    gdp INT,
    total_bases INT,

    game_avg DECIMAL(7,6),
    cumulative_avg DECIMAL(7,6),
    slg DECIMAL(7,6),
    month TINYINT,

    PRIMARY KEY (player_id, season, game_number),

    FOREIGN KEY (player_id, season)
        REFERENCES season_stats(player_id, season),

    INDEX idx_game_date (game_date),
    INDEX idx_opponent (opponent)
);

-- 4. Roster History

CREATE TABLE IF NOT EXISTS roster_history (
    player_id INT NOT NULL,
    season SMALLINT NOT NULL,
    team VARCHAR(30),
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    days INT NOT NULL,

    status ENUM(
        'registered',
        'unregistered'
    ) NOT NULL,

    registration_period INT,

    PRIMARY KEY (player_id, start_date),

    FOREIGN KEY (player_id, season)
        REFERENCES season_stats(player_id, season)
);
