-- Requires a compatible PostgreSQL server with Apache AGE installed; run separately from production.
CREATE EXTENSION IF NOT EXISTS age;
LOAD 'age';
SET search_path = ag_catalog, "$user", public;
SELECT create_graph('graveyard_research');
