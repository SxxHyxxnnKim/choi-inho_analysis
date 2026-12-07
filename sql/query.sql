USE baseball_analysis;

SELECT * FROM players;
SELECT * FROM season_stats;
SELECT * FROM game_logs;
SELECT * FROM roster_history;

ALTER TABLE season_stats
    ADD COLUMN sf INT,
    ADD COLUMN babip DECIMAL(6, 5);
    
DESCRIBE season_stats;

ALTER TABLE season_stats
    MODIFY COLUMN sf INT NOT NULL,
    MODIFY COLUMN babip DECIMAL(6, 5) NOT NULL;