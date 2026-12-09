CREATE TABLE IF NOT EXISTS weather_data (
    date DATE PRIMARY KEY,
    temperature NUMERIC(6, 2),
    feels_like NUMERIC(6, 2),
    humidity NUMERIC(5, 2) CHECK (humidity IS NULL OR (humidity >= 0 AND humidity <= 100)),
    precipitation NUMERIC(8, 3) CHECK (precipitation IS NULL OR precipitation >= 0),
    wind_speed NUMERIC(8, 2) CHECK (wind_speed IS NULL OR wind_speed >= 0)
);

CREATE TABLE IF NOT EXISTS air_quality_data (
    date DATE NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    pm2_5 NUMERIC(8, 3) CHECK (pm2_5 IS NULL OR pm2_5 >= 0),
    pm10 NUMERIC(8, 3) CHECK (pm10 IS NULL OR pm10 >= 0),
    us_aqi INTEGER CHECK (us_aqi IS NULL OR us_aqi >= 0),
    china_aqi INTEGER CHECK (china_aqi IS NULL OR china_aqi >= 0),
    primary_pollutant VARCHAR(20),
    PRIMARY KEY (date, city, state, country)
);

CREATE TABLE IF NOT EXISTS merged_data (
    date DATE NOT NULL,
    city VARCHAR(100) NOT NULL,
    state VARCHAR(100) NOT NULL,
    country VARCHAR(100) NOT NULL,
    temperature NUMERIC(6, 2),
    feels_like NUMERIC(6, 2),
    humidity NUMERIC(5, 2) CHECK (humidity IS NULL OR (humidity >= 0 AND humidity <= 100)),
    precipitation NUMERIC(8, 3) CHECK (precipitation IS NULL OR precipitation >= 0),
    wind_speed NUMERIC(8, 2) CHECK (wind_speed IS NULL OR wind_speed >= 0),
    pm2_5 NUMERIC(8, 3) CHECK (pm2_5 IS NULL OR pm2_5 >= 0),
    pm10 NUMERIC(8, 3) CHECK (pm10 IS NULL OR pm10 >= 0),
    us_aqi INTEGER CHECK (us_aqi IS NULL OR us_aqi >= 0),
    china_aqi INTEGER CHECK (china_aqi IS NULL OR china_aqi >= 0),
    primary_pollutant VARCHAR(20),
    PRIMARY KEY (date, city, state, country),
    FOREIGN KEY (date) REFERENCES weather_data(date)
);

CREATE INDEX IF NOT EXISTS idx_weather_data_date
    ON weather_data (date);

CREATE INDEX IF NOT EXISTS idx_air_quality_location_date
    ON air_quality_data (country, state, city, date);

CREATE INDEX IF NOT EXISTS idx_merged_location_date
    ON merged_data (country, state, city, date);