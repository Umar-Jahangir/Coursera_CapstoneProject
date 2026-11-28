# AccountOps capstone project report

**Cloud-native customer account management with an automated DevSecOps pipeline**  
Independent local demonstration aligned with the IBM DevOps Capstone Project.

## Problem and scope

A customer operations team needs one searchable directory to register accounts, update contact and company details, manage lifecycle status and review an auditable record of changes. The project uses synthetic customers and `example.test` addresses. It covers lifecycle operations, persistence, validation, service health, audit delivery, testing, release automation and monitoring configuration.

The local repository begins with seven user stories and six sprint themes covering setup, REST and persistence, frontend, quality, security and deployment. The backlog records estimates and measurable acceptance criteria. The Kanban board shows the results of this execution. The milestones reflect actual changes with a fresh local Git history. Generic AccountOps scaffolding already present locally supplied the initial implementation. The update retry contract, dependency restore, evidence tooling and socket-free React integration were developed and verified in this workspace.

## Curriculum alignment

| Official capstone module | AccountOps application |
|---|---|
| Create and Execute Sprint Plans | Commit the backlog, acceptance criteria, sprint plan and working Kanban board. |
| Develop a RESTful Service Using Test Driven Development (TDD) | Implement persistent CRUD with validation, test the HTTP contract and show Red and Green for a repeated PUT. |
| Add Continuous Integration (CI) and Security to a Repository | Configure GitHub Actions and run a local pipeline with quality and defensive checks. |
| Deploy Your Application to Kubernetes | Supply Kind deployment workflow with two Deployments, two ClusterIP Services, probes, resource limits and SQLite PVCs. Run offline validation and deployment preflight. |
| Build an Automated CD DevOps Pipeline | Configure image build, image scanning, Compose rollout and smoke gates. Include a Tekton post-deployment verification task. |
| Final Submission and Evaluation | Demonstrate API, database, React DOM, activity, coverage, release and metric evidence in the academic deliverables. |
| Final Exam | Address the underlying engineering concepts in the technical viva document. |

[IBM DevOps Capstone Project](https://www.coursera.org/learn/devops-capstone-project)

## Functional acceptance

- Register a customer with a required name, email, company and status. The API normalizes email case and uses a database unique constraint.
- List accounts with offset pagination and case-insensitive literal search by name, email or company. Filter by active, pending or inactive state.
- Read and edit an account by ID. Identical normalized PUT retries preserve the update timestamp and generate no extra activity.
- Soft-deactivate an account while preserving records and events. Repeated deactivation is idempotent.
- Render service status, account totals, recent accounts, API documentation and activity data from real backend responses.
- Return consistent JSON errors and HTTP-specific status codes. Display action feedback and validation errors in the React interface.

## Architecture and data ownership

The React interface uses Tailwind utilities and esbuild. Its default origin serves the bundled UI, REST routes, OpenAPI reference and metrics. FastAPI and SQLAlchemy power two independently runnable services. FastAPI was available from the local dependency cache. Flask remains the framework taught in the official course. A lightweight native profile uses SQLite. The Compose definition provisions separate PostgreSQL instances. The Kind definition uses one SQLite PVC for each service.

The Account service owns `accounts`, `outbox` and its schema revision. A successful write commits the account and corresponding outbox record together. A background relay reads waiting events and sends them to the Activity service over private HTTP with a shared key. The Activity service owns its own schema revision and `events`, keyed by event UUID. It treats repeated receipt of an event as success. The Account service removes an outbox row after successful delivery. Failed deliveries remain queued. The account ID in the Activity database is a logical reference across services.

The local test profile used a pipe instead of the HTTP network hop because the shell blocked listeners. It executed the same Account API, Activity API, event validation, outbox behavior and SQLAlchemy persistence. The Activity service ran in a separate process. The report distinguishes application verification from environment-level HTTP and container verification.

## API contracts

| Endpoint | Behavior |
|---|---|
| `GET /api/accounts` | Filterable and paginated directory. |
| `POST /api/accounts` | Create a record with 201. Duplicate email returns 409. |
| `GET /api/accounts/{id}` | Fetch a record with 200 or return 404. |
| `PUT /api/accounts/{id}` | Update editable fields. A duplicate email returns 409. |
| `DELETE /api/accounts/{id}` | Soft-deactivate with 200 or return 404. |
| `GET /api/accounts/search` | Search by name, email or company, with optional status filter. |
| `GET /api/summary` | Return aggregate dashboard totals and pending event count. |
| `GET /api/activity` | Return recent delivered events. An upstream outage returns 503. |
| `GET /health` | Process liveness. |
| `GET /ready` | Database readiness. An unavailable database returns 503. |
| `GET /metrics` | Return Prometheus-format counters and histograms. |
| `GET /api/telemetry` | Return recent summarized request metrics for the UI. |
| `GET /docs`, `GET /openapi.json` | Render the in-app OpenAPI reference and supply its machine-readable schema. |

The ASGI test performed the lifecycle and refreshed the directory from persisted rows. The JSON schema exported during that execution is in the evidence archive. See the architecture diagrams for sequence, component, data, delivery and monitoring flows.

## Tests and results

Eleven tests passed. They cover create and read, list and search, update and soft delete, duplicates, bad inputs, missing records, persisted state, readiness, body policy, same-origin controls, audit credentials, deduplication and retry. The built React bundle passed six workflow checks under JSDOM with actual service responses. That test changed an account through the UI, confirmed status and audit events in the DOM, and opened the generated API reference and service status views.

The Red run failed because an identical normalized PUT changed the timestamp. Green passed after the implementation compared normalized payload fields to stored fields and skipped writes with no material changes.

| Module | Executed lines | Line coverage |
|---|---:|---:|
| Account | 173 of 175 | 98.86% |
| Activity | 42 of 48 | 87.50% |
| Telemetry and middleware | 147 of 147 | 100.00% |
| Storage | 54 of 55 | 98.18% |

The threshold is 95% for core Account code. The measurement is executable-line coverage from Python `trace`. The two missed Account lines are the catch and logging path for a background outbox database exception. Activity's unanswered lines include concurrent insert recovery. Further branch and browser layout coverage are outside this result.

## Delivery, security and monitoring

The diagnostic pipeline executed source preparation, dependency checks, formatting and syntax, the frontend build, deployment config checks, unit and integration tests, the coverage gate, the DOM workflow, scoped defensive source checks and the independent-service smoke. It exited 1 because it could not complete the release gates. GitHub Actions is configured in the local repository. A remote run was outside this execution.

The local static check examined 30 source files and reported zero matches for its selected rules. Runtime tests verified invalid input, rejected cross-origin writes, headers and rejected audit credentials. Bandit, pip-audit and Trivy were unavailable. Docker Compose parsed the configuration, then daemon access prevented image build, image scanning and deployment. Kind and kubectl were missing and the Kind preflight exited 1. Eight Kubernetes documents and the Tekton resource passed local structure checks. The Tekton workflow remains unrun.

The smoke generated 49 accounted requests, including 30 controlled directory requests and a deliberate 404 for a missing record. `/metrics` returned counters and histogram data, and the run produced 49 structured Account request log entries. The Grafana dashboard definition includes request count, request rate, P95 latency, server errors and scrape availability. Prometheus collection and Grafana rendering require a runnable Compose environment.

## Reproduce the implementation

Extract the source ZIP and run the commands from `AccountOps/` on a workstation that permits loopback listeners. Python 3.11 and Node 22.22.2+ or a compatible newer LTS are required.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
npm --prefix frontend ci
npm --prefix frontend run build
.venv/bin/python -m scripts.coverage_check
npm --prefix frontend run test:dom
.venv/bin/python -m scripts.smoke --asgi
./scripts/native.sh
```

In another terminal, run `node scripts/demo.mjs` to populate the directory, then open the dashboard at `http://127.0.0.1:8080/`, OpenAPI at `http://127.0.0.1:8080/docs`, and metrics at `http://127.0.0.1:8080/metrics`. The Activity API listens internally on port 8081 in the native profile.

Run `./scripts/generate-env.sh` and `docker compose up -d --build --wait` to use PostgreSQL and monitoring. Prometheus uses `http://127.0.0.1:9090/` and the provisioned Grafana dashboard uses `http://127.0.0.1:3000/d/accountops`. Run `./scripts/workload.sh` to create traffic. The scripts and README describe the full release, Kind and Tekton prerequisites. This local demo intentionally has no end-user login or authorization and is scoped to a trusted development host with synthetic records.
