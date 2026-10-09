# Governed Databricks Lakehouse with Unity Catalog

An independent portfolio project built with public or generated data to develop
hands-on skills. It is not employer work and contains no employer data.

**Status:** Databricks bundle, Delta ingestion, Unity Catalog hierarchy and least-privilege assets implemented and tested locally.

## Purpose

Implement a bounded Delta Lake pipeline in a real Databricks workspace and govern it through Unity Catalog securables, grants and lineage.

## Delivered

- Databricks CLI 1.20.0 and Free Edition-compatible serverless bundle configuration
- Catalog, schema and Delta table setup
- Least-privilege grants and negative access tests
- Lineage or exported metadata evidence
- Reproducible notebooks or source files

## Evidence status

| Claim | Evidence level | Evidence |
|---|---|---|
| Unity Catalog | tested_local | catalog, schema, table, tags and grants encoded; authenticated creation remains separate |
| Databricks | tested_local | CLI installed; bundle and job assets pass local validation |
| Delta Lake | tested_local | Delta DDL, change data feed and idempotent merge implemented |
| governance | tested_local | engineer/analyst roles, grants and explicit analyst MODIFY revocation tested in assets |

Run `make validate` or `make evidence`. Workspace execution will move these claims to `verified_live` after account authentication; it does not erase the implemented and locally tested evidence.

Deployment readiness was checked on 2026-10-09. Databricks CLI 1.20.0 and Azure CLI 2.91.0 are installed. The bundle uses a serverless notebook job because Free Edition does not support classic compute. A saved Databricks profile and workspace URL are still required before deployment. The redacted result is saved at `evidence/cloud_deployment_readiness.json`.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
