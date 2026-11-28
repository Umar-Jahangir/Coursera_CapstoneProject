# Migration 001 — account and activity schemas

Each service calls `Store.migrate` at startup against its own database. Revision 001
creates `schema_version` and the appropriate SQLAlchemy model tables, then records
version 1. It is idempotent after the first commit. The current demo uses one
replica per store. Before concurrent initialization or schema evolution, move
migration execution to a single controlled deployment job with versioned change
scripts and database backup.
