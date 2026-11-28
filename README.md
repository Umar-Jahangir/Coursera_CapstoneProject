# AccountOps

AccountOps is an independent local demonstration aligned with the IBM DevOps
Capstone. The React console uses a FastAPI REST application. SQLAlchemy persists
customers and an outbox, while an independently runnable Activity service owns its
own store. The browser serves from the Account API origin.

## Run natively

Requires Python 3.11 or newer, Node 22.22.2 or a compatible newer LTS release and a host that permits loopback
listeners. Run from this directory.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
npm --prefix frontend ci --no-audit --no-fund
npm --prefix frontend run build
./scripts/native.sh
```

In a second terminal, run `node scripts/demo.mjs` and open
[AccountOps](http://127.0.0.1:8080/). The API reference is at
[`/docs`](http://127.0.0.1:8080/docs), the OpenAPI document at
[`/openapi.json`](http://127.0.0.1:8080/openapi.json), and the metric exposition
at [`/metrics`](http://127.0.0.1:8080/metrics). Native data uses SQLite files in
`.runtime/`. Stop both processes with Ctrl+C.

## Docker Compose and monitoring

```bash
./scripts/generate-env.sh
docker compose up -d --build --wait
node scripts/demo.mjs
./scripts/workload.sh
.venv/bin/python -m scripts.smoke
```

Compose uses two independent PostgreSQL stores. Prometheus listens on
[9090](http://127.0.0.1:9090/), and the provisioned Grafana dashboard is at
[3000/d/accountops](http://127.0.0.1:3000/d/accountops). Sign in to Grafana as
`admin` using the local `GRAFANA_PASSWORD` value. Keep `.env` private.
Use `docker compose down` to stop the stack and retain data volumes.

## Kubernetes and Tekton

With Docker, Kind and kubectl installed, run `./scripts/deploy-kind.sh`.
The script loads the local image, creates an account-specific namespace and Secret,
validates server-side, and waits for both deployments. The Kind profile uses SQLite
on one PVC per service. Run
`kubectl --context kind-accountops -n accountops port-forward service/accounts 8080:8080`
to open the same UI. With Tekton Pipelines already installed, apply
`infrastructure/tekton.yaml` and create a PipelineRun from
`accountops-verify`. It verifies an existing deployment. The shell pipeline
handles the build and deployment stages.

## Tests and quality

```bash
.venv/bin/pip install -r requirements-dev.txt
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python -m scripts.coverage_check
.venv/bin/python -m scripts.smoke --asgi
npm --prefix frontend run test:dom
cd frontend
npx playwright install chromium
npm test
```

Run browser tests against a running HTTP instance. Set `ACCOUNTOPS_SCREENSHOTS`
to a writable directory to save captures. The JSDOM test executes the production React bundle, routes its actual fetch calls to both services and verifies application state in the DOM. It is a socket-free integration test. Browser rendering and responsiveness are covered by the Playwright workflow. The ASGI smoke uses an independent audit
process and a pipe-based adapter for restricted execution environments. It creates
evidence databases under `.runtime/evidence`.

`./scripts/pipeline.sh --full` installs dependencies, builds assets, executes the core
gate, runs Bandit, pip-audit and Trivy when present, and deploys and verifies Compose.
Install those three scanners before a full release run. Diagnostic mode keeps the
non-network verification available but returns nonzero when release stages are blocked.
GitHub Actions is configured from the same script.

## API behavior and access

| Method and route | Behavior |
| --- | --- |
| GET /api/accounts | Filterable, paginated directory |
| GET /api/accounts/search | Case-insensitive literal search by name, email or company |
| POST /api/accounts | Create, 201. Duplicate email, 409 |
| GET /api/accounts/{account_id} | Read, 200 or 404 |
| PUT /api/accounts/{account_id} | Replace editable fields, 200, 404 or 409. An identical normalized retry preserves timestamp and audit history |
| DELETE /api/accounts/{account_id} | Idempotent soft deactivation, 200 or 404 |
| GET /api/activity | Read events, or 503 during activity outage |
| GET /api/summary | Dashboard status totals and pending outbox count |
| GET /health and /ready | Liveness and database readiness |
| GET /metrics and /api/telemetry | Request counters, histogram and summary |

The local interface operates without end-user authentication and should run only
on a trusted host with synthetic data. Public deployment would require user
identity, RBAC, TLS, rate limiting and an appropriate network boundary. Browser
writes are same-origin. Internal audit writes require the environment-provided
shared key. Structured server logs include route templates and status, with no
email, request body or token fields.
