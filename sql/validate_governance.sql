SHOW GRANTS ON CATALOG archit_portfolio;
SHOW GRANTS ON SCHEMA archit_portfolio.fleet_governance;
SHOW GRANTS ON TABLE archit_portfolio.fleet_governance.fleet_telemetry;
DESCRIBE HISTORY archit_portfolio.fleet_governance.fleet_telemetry;
SELECT COUNT(*) AS row_count, COUNT(DISTINCT event_id) AS distinct_event_ids
FROM archit_portfolio.fleet_governance.fleet_telemetry;
