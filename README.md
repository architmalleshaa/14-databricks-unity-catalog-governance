# Governed Databricks Lakehouse with Unity Catalog

An independent portfolio project built with public or generated data to develop
hands-on skills. It is not employer work and contains no employer data.

**Status:** Planned. Scaffold and evidence gates created on 2026-10-08.
Nothing in this repository is resume-ready until evidence.json marks the
corresponding claim verified.

## Purpose

Implement a bounded Delta Lake pipeline in a real Databricks workspace and govern it through Unity Catalog securables, grants and lineage.

## Intended deliverables

- Workspace prerequisite and cost or access record
- Catalog, schema and Delta table setup
- Least-privilege grants and negative access tests
- Lineage or exported metadata evidence
- Reproducible notebooks or source files

## Evidence status

| Intended claim | Status | Completion requirements |
|---|---|---|
| Unity_Catalog | planned | actual catalog, schema and table assets created, grants tested with distinct principals, lineage evidence exported |
| Databricks | planned | source assets run in a real workspace, job or run output saved |
| Delta_Lake | planned | Delta tables created, incremental load tested, history evidence saved |
| governance | planned | ownership and least-privilege model documented, access-denied and access-granted tests recorded |

Run make status to display the evidence state. Make evidence must remain closed
until implementation, tests, measurements and evidence paths are complete.

## Delivery method

The project uses a prioritized backlog, sprint goals, acceptance criteria,
decision records and retrospectives. These document Agile practices for this
independent project; they do not imply employment on a Scrum team.
