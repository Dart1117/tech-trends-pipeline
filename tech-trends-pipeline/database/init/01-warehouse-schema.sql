\connect warehouse;

CREATE TABLE IF NOT EXISTS dim_language (
    language_id SERIAL PRIMARY KEY,
    language_name TEXT UNIQUE
);

CREATE TABLE IF NOT EXISTS dim_repository (
    repo_id SERIAL PRIMARY KEY,
    repo_name TEXT,
    owner TEXT,
    language_id INT REFERENCES dim_language(language_id)
);

CREATE TABLE IF NOT EXISTS dim_date (
    date_id SERIAL PRIMARY KEY,
    created_at DATE
);

CREATE TABLE IF NOT EXISTS fact_repo_metrics (
    fact_id SERIAL PRIMARY KEY,
    repo_id INT REFERENCES dim_repository(repo_id),
    date_id INT REFERENCES dim_date(date_id),
    stars INT,
    forks INT,
    issues INT
);

