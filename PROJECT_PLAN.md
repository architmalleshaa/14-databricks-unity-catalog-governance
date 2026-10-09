# Project Plan: Governed Databricks Lakehouse with Unity Catalog

## Problem

Implement a bounded Delta Lake pipeline in a real Databricks workspace and govern it through Unity Catalog securables, grants and lineage.

## Completion standard

1. A clean environment runs the documented setup, data, run and test flow.
2. Functional, failure-path and reproducibility tests pass.
3. Measurements are generated from saved runs rather than estimates.
4. The evidence ledger links every claim to code, tests and measured artifacts.
5. Archit completes the exercises and can explain architecture, trade-offs,
   failures and limitations.
6. Evidence is labeled planned, implemented, tested_local or verified_live without blocking accurate implementation wording.

## Deliverables

- Workspace prerequisite and cost or access record
- Catalog, schema and Delta table setup
- Least-privilege grants and negative access tests
- Lineage or exported metadata evidence
- Reproducible notebooks or source files

## First sprint

- Confirm access to a Unity Catalog-enabled workspace
- Document the securable hierarchy and personas
- Create a bounded public dataset contract
- Implement one catalog, schema and managed Delta table

## Explicit non-claims

- The scaffold is not a completed project.
- No employer, production or team-Scrum experience is created by this work.
- No result may be stated until its measurement artifact is saved.
