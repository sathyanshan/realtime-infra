CREATE USER iceberg_user WITH PASSWORD 'iceberg_pass';
CREATE DATABASE iceberg_catalog OWNER iceberg_user;

CREATE USER app_user WITH PASSWORD 'app_pass';
CREATE DATABASE appdb OWNER app_user;


\connect iceberg_catalog

GRANT ALL ON SCHEMA public TO iceberg_user;
ALTER SCHEMA public OWNER TO iceberg_user;


\connect appdb

GRANT ALL ON SCHEMA public TO app_user;
ALTER SCHEMA public OWNER TO app_user;