# Governance Model

The securable hierarchy is catalog → schema → Delta table. Data engineers receive catalog/schema usage plus create, modify and select privileges. Data analysts receive catalog/schema usage and table select only; modify is explicitly revoked. The table carries classification and domain tags, and change data feed plus Delta history support operational auditability.

The bundle contains no credentials. Authentication stays in the Databricks CLI profile. Local tests prove the assets and privilege model are present; an authenticated workspace run is recorded separately when a workspace is available.
