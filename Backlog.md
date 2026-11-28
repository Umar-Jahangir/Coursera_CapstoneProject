# AccountOps Agile plan

## Problem and scope

A support team needs a single directory for synthetic customer accounts and a verifiable record of account changes. The project must expose a browser dashboard, REST contracts, durable CRUD, independently stored audit activity and service health. The NFRs are input validation, testable behavior, recoverable audit delivery, loopback deployment, no personal data, reproducible build and measurable HTTP behavior.

| ID | Sprint | Points | User story | Acceptance criteria |
|---|---:|---:|---|---|
| AO-01 | 1 | 3 | As a maintainer, I want a documented service baseline, so that development is reproducible. | Local repository exists and invalid status transitions have a written API contract. |
| AO-02 | 2 | 8 | As a support operator, I want to create and edit customer records, so that the directory stays current. | Valid create returns 201; normalized duplicate is 409; edit and read persist across sessions. |
| AO-03 | 2 | 5 | As a support operator, I want search and deactivation, so that I can find records and suspend access. | Filters and pages are consistent; soft delete preserves history; repeated delete is idempotent. |
| AO-04 | 3 | 8 | As a support operator, I want a dashboard and activity history, so that I can manage customers through a browser. | Cards and lists use live APIs; forms report errors; activity results originate from the second service. |
| AO-05 | 4 | 5 | As a maintainer, I want automated tests and coverage, so that regressions stop the pipeline. | Contract, boundary, persistence and failure tests execute with at least 95% core line coverage. |
| AO-06 | 5 | 5 | As a release engineer, I want release security gates and containers, so that builds are repeatable. | Pipeline checks source, scans configured artifacts and reports tool/daemon failures explicitly. |
| AO-07 | 6 | 5 | As an operator, I want probes and metrics, so that I can verify delivery and service behavior. | Readiness checks storage; live metrics respond to traffic; Kubernetes and dashboard configs are validated and attempts logged. |

Sprint 1 defines the core contract. Sprint 2 implements REST and persistence. Sprint 3 connects the UI and audit service. Sprint 4 verifies contracts, scenarios and coverage. Sprint 5 configures security and containers. Sprint 6 validates delivery, monitoring and evidence. Test at the API boundary, exercise the second service in a separate process, run browser flows where the environment supports them, and verify actual database rows.
