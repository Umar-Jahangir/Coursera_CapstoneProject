# Final validation report

**IBM DevOps and Software Engineering Professional Certificate portfolio**  
**Workspace date** 28 November 2026

## Presentation and curriculum

| Check | Result |
|---|---|
| Presentation structure | 68 editable widescreen slides and 68 embedded speaker-notes parts. Open XML content, references and internal package relationships parsed. |
| PDF | 68 text-bearing pages at 960 × 540 points. The generator read the finished PPTX and rendered it using Qt. Poppler rendered every page as a PNG. |
| Visual review | Inspected nine contact sheets covering all 68 slides, then rechecked revised course and capstone slides at full render size. The final PDF has no text outside the page boundaries. |
| Native Office rendering | LibreOffice 26.8 headless export exited 1 before producing a PDF in this environment. PowerPoint desktop compatibility remains unverified. |
| Curriculum | The 15 official course pages were opened. The 76 module headings and per-course counts were matched against Coursera. Each heading appears on its assigned editable slide. The standalone matrix gives the slide mappings. |
| Credentials | 16 unique supplied PDFs, including the professional credential. All copies match the original SHA-256 hashes. Titles, recipient, dates and embedded verification links were read from the source files. No missing credentials and no new downloads were required. All 16 pages were rendered at 250 dpi and visually checked. |
| Supporting material | 68 separate note sections, 64 viva questions with answers, project report, diagrams, curriculum coverage, source manifest and evidence map. |

The reference PDF guided the course-by-course progression. Institutional fields other than the credential holder's name remain editable. The credential evidence documents program completion. AccountOps is an independent demonstration and uses its own current-run evidence.

## Capstone and delivery

| Check | Result |
|---|---|
| Repository | Fresh local Git repository with Agile plan, scaffold import, test contract, implementation and verification milestones. |
| API and persistence | Real Account and independent Activity services executed through ASGI and pipes. Synthetic CRUD, search, deactivation, outbox delivery, actual SQLite queries and nine OpenAPI paths verified. |
| Tests | 11 Python tests passed. Core Account executable-line coverage was 173/175 or 98.86%, using Python's standard-library tracer. Six additional real API-backed React workflow checks passed under JSDOM. |
| TDD | The first replay failed because identical PUT changed the timestamp. The passing test confirmed a stable timestamp and exactly one update event. |
| Browser and local URLs | Native listeners on ports 8080 and 8081 were blocked. Chrome failed during Playwright startup, so no live browser or HTTP service screenshot was available. The package contains the executable browser test. |
| CI/CD | Diagnostic pipeline ran and exited 1 due to release-stage prerequisites. Its source, dependency, syntax, build, configuration, tests, coverage, React DOM and two-service smoke checks passed. GitHub Actions is configured locally. |
| Security | Scoped defensive check examined 30 source files and found zero matches. Runtime tests exercised body limits, header policy, origin restrictions and audit credentials. Bandit, pip-audit and Trivy remain unexecuted. |
| Docker and PostgreSQL | Compose configuration parsed. Both deployment and service inspection requests hit a Docker daemon permissions error. PostgreSQL is specified in Compose and remains unverified here. |
| Kubernetes and Tekton | Eight Kubernetes documents passed local structural validation. Cluster preflight exited 1 with Kind and kubectl unavailable. Tekton configuration is included and remains unrun. |
| Observability | Live API metrics and 49 structured request entries came from the ASGI workload. Prometheus scraping and Grafana's five configured panels were not launched. |
| Evidence | 20 labeled PNGs rendered from actual saved execution output or Agile records. Browser, container, pod, Prometheus-query and Grafana dashboard captures remain unavailable. |

FastAPI and SQLite are the verified local stack. The curriculum uses Flask, and the packaged Compose profile is configured for PostgreSQL. JavaScript and Python dependencies were restored from locally available pinned packages for this run.

## Package and reproduction checks

- Verified the archives, expected contents, original credential hashes, evidence records and excluded runtime paths. The source and generation packages exclude virtual environments, browser profiles, private environment files, Git internals and dependency directories.
- Extracted the capstone archive to a new directory and reproduced the frontend build, Python tests, coverage gate, React DOM workflow and isolated Activity-service smoke with the same locally available dependencies.
- Extracted and rebuilt the PowerPoint generation archive. The rebuilt slide package parts and speaker notes matched the submitted artifacts.
- The intended native address is `http://127.0.0.1:8080/` with `/docs` and `/metrics` on the same port. The Compose profile provides Prometheus on `http://127.0.0.1:9090/` and Grafana on `http://127.0.0.1:3000/d/accountops`. These addresses require a host that permits the corresponding services to bind and start.

Supporting files include `reports/validation.log`, `reports/archive-reproduction.log`, `reports/presentation-reproduction.log`, `reports/libreoffice.log`, the security summary and the evidence report.
