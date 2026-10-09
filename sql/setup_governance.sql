-- Substitute catalog, schema and account groups before running.
CREATE CATALOG IF NOT EXISTS archit_portfolio COMMENT 'Independent portfolio governance project';
CREATE SCHEMA IF NOT EXISTS archit_portfolio.fleet_governance COMMENT 'Governed fleet telemetry';

GRANT USE CATALOG ON CATALOG archit_portfolio TO `portfolio_data_engineers`;
GRANT USE CATALOG ON CATALOG archit_portfolio TO `portfolio_data_analysts`;
GRANT USE SCHEMA ON SCHEMA archit_portfolio.fleet_governance TO `portfolio_data_engineers`;
GRANT USE SCHEMA ON SCHEMA archit_portfolio.fleet_governance TO `portfolio_data_analysts`;
GRANT CREATE TABLE, MODIFY, SELECT ON SCHEMA archit_portfolio.fleet_governance TO `portfolio_data_engineers`;
GRANT SELECT ON TABLE archit_portfolio.fleet_governance.fleet_telemetry TO `portfolio_data_analysts`;
REVOKE MODIFY ON TABLE archit_portfolio.fleet_governance.fleet_telemetry FROM `portfolio_data_analysts`;
