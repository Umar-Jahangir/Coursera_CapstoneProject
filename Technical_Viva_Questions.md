# Technical viva questions and answers

## DevOps and cloud computing

1. **What is DevOps?** DevOps is a way of developing and operating software with shared responsibility, automation and short feedback cycles. A team plans, builds, releases and observes the software together.
2. **Why are small batches useful?** A small change is easier to review, test and reverse. If a release fails, there are fewer changes to investigate.
3. **What is infrastructure as code?** Infrastructure as code describes a desired environment in versioned files. An automation tool can review, recreate and reconcile the environment using those files.
4. **How does elasticity differ from scalability?** Scalability is the ability to handle more work by adding capacity. Elasticity adjusts capacity up or down as demand changes.
5. **What is the difference between IaaS, PaaS and SaaS?** IaaS provides infrastructure such as virtual machines. PaaS provides a managed environment for deploying applications. SaaS delivers a complete application to its users.
6. **When would object storage be useful?** It suits files addressed by keys, such as backups, screenshots or exported reports. An account directory requires database operations such as unique constraints and transactional updates.
7. **What is shared responsibility in cloud security?** The provider protects its managed infrastructure and services. The tenant remains responsible for the workload's configuration, identities, data and code according to the service model.
8. **What does serverless mean?** A provider operates the servers and runtime. A developer deploys code or a container and configures invocation, scaling and dependencies.

## Agile, software engineering, Git and Linux

9. **What is a user story?** A story describes a user, a desired capability and its purpose. Acceptance criteria specify how to tell whether the capability works.
10. **What is the difference between product backlog and sprint backlog?** The product backlog is an ordered list of possible work. The sprint backlog contains selected work and the plan supporting the sprint goal.
11. **What is a story point?** It is a relative estimate of the effort, complexity and uncertainty of a story for a given team. Comparing points across unrelated teams is unreliable.
12. **How do Scrum and Kanban relate?** Scrum structures work with sprint goals, events and increments. A Kanban board visualizes workflow and can show work in progress within a Scrum team.
13. **What is a sprint retrospective?** The team reviews how it worked and identifies specific improvements to try before or during the next sprint.
14. **What is a non-functional requirement in AccountOps?** Durable audit delivery is a quality requirement. The account change and its outbox record must persist together even during a temporary event-service outage.
15. **What does Git record?** Git stores commits as snapshots and links them through their parents. A branch is a movable name pointing to a commit.
16. **What is the difference between clone and fork?** A clone is a local copy of a repository. A fork is a separate hosted repository derived from another repository.
17. **How do the index and working tree differ?** The working tree represents files on disk. The index records what will be included in the next commit.
18. **What is the purpose of a pull request?** It proposes a branch for integration and provides a place for discussion, review and automated checks.
19. **How does a shell pipeline work?** The pipe sends one program's standard output to the next program's standard input. Bash's `pipefail` exposes earlier command failures in an automation pipeline.
20. **What is the role of environment variables?** They provide runtime configuration independently of source code. Secret values should come from a protected local file or secret store and should be excluded from source control.

## Python, APIs and AccountOps

21. **How was the HTTP framework selected?** The choice should follow constraints such as deployment, library availability, type validation and the project's contracts. IBM uses Flask. AccountOps uses FastAPI with Pydantic and generated OpenAPI.
22. **How does Flask route a request?** It matches a URL and HTTP method to a registered view function. The view converts input into application behavior and returns a response.
23. **What is an ASGI application?** It receives requests through an asynchronous Python interface. A server such as Uvicorn normally listens on a socket, while an ASGI test transport may invoke the application directly.
24. **What is a REST resource?** A resource is a concept exposed through an identifier, such as an account at `/api/accounts/7`. HTTP methods define the operation applied to that resource.
25. **What does an OpenAPI document contain?** It describes paths, methods, inputs, response schemas and other API contract metadata in machine-readable form.
26. **When does AccountOps return 201, 400, 404 and 409?** It returns 201 for successful creation, 400 for invalid inputs, 404 for a missing record and 409 for a duplicate normalized email.
27. **What is idempotency?** Applying an operation again has the same intended effect as the first application. A repeated deactivation leaves the same inactive state and AccountOps avoids a second deactivation event.
28. **Why retain deactivated records?** Soft deactivation preserves references and history. The status prevents confusion with active accounts while keeping the existing identity available to auditors and operators.
29. **Why should account search escape wildcards?** Search input should match predictable literal text. SQL pattern symbols such as the percent sign otherwise have special matching semantics.
30. **What does SQLAlchemy do?** The ORM maps Python classes to tables, creates parameterized statements and manages transactions across a session.
31. **Why put the outbox in the same database transaction?** It closes the gap between updating a record and recording the intent to notify another service. Either both persist or both roll back.
32. **How can the audit service receive a duplicate?** If the event is committed by the receiver and the sender loses the acknowledgement, the sender may retry it. A unique event ID allows safe replay.
33. **What does eventual consistency mean here?** The account change is visible immediately in the account store. The activity history may catch up shortly after relay delivery.
34. **What is database ownership?** Each service controls its schema and reads or writes it directly. The other service obtains data through an interface.
35. **What is database readiness?** The service checks it can make a lightweight query to the database. A probe can then withhold traffic from a process that is running but unable to serve requests.

## Testing, containers and delivery

36. **What is red, green, refactor?** Add an executable test and observe its failure, implement behavior so it passes, and then improve the code while keeping the test passing.
37. **What is BDD?** Behavior-driven development describes expected behavior with examples in domain language. A Given/When/Then scenario gives initial state, action and expected result.
38. **How do unit, integration and browser tests differ?** A unit test isolates a behavior. An integration test exercises interacting components. A browser test drives user actions and verifies their visible outcomes.
39. **Why use a mock transport in a test?** It checks request construction, headers and response handling under controlled conditions. A separate live network check is needed to prove that the deployed path can communicate.
40. **What does 98.86% coverage describe?** The Python standard-library tracer counted 173 of 175 executable lines in the core account module. It measures line execution. Branch behavior, UI execution and infrastructure each require their own evidence.
41. **What is a container image?** It is a packaged file system and runtime metadata. A container is an isolated process started using that image.
42. **Why use a multi-stage image build?** Build tools run in a build stage. The final image copies the artifacts it needs and carries fewer build dependencies.
43. **What does Compose add?** It declares how multiple services, networks and volumes work together. A single project command can create the stack in a Docker environment.
44. **How do Pods, Deployments and Services differ?** A Pod runs one or more cooperating containers. A Deployment maintains the desired Pod rollout. A Service offers a stable discovery and network address.
45. **What is a Kubernetes PVC?** A PersistentVolumeClaim requests persistent storage. A Deployment mounts the allocated volume so state can survive replacement of a Pod.
46. **What are the three Kubernetes probe types?** Startup waits for initial startup. Readiness determines traffic eligibility. Liveness detects an unhealthy process that should be restarted.
47. **What is CI?** Continuous integration verifies incremental code changes with shared automation, commonly on every push or pull request.
48. **How do continuous delivery and continuous deployment differ?** Continuous delivery keeps a change ready for release, potentially with a decision checkpoint. Continuous deployment automatically promotes every change that passes the gates.
49. **What is Tekton?** Tekton defines reusable Kubernetes-native tasks and pipelines. The supplied AccountOps task describes a smoke check for an existing deployment.
50. **How would you interpret an exit code of 1 from the AccountOps pipeline?** Read each stage outcome. In the observed diagnostic run the local gates passed, while release and third-party scan prerequisites blocked a full run.
51. **What is GitOps?** Desired runtime configuration is stored in Git, and a controller reconciles the runtime toward the reviewed configuration.

## Security and observability

52. **Why use parameter binding?** It passes data separately from the query syntax. Typed server-side validation and database constraints enforce additional rules about what is accepted.
53. **What is the difference between SAST, DAST and SCA?** SAST inspects code, DAST examines a running application, and SCA compares dependency information against known issues and policies.
54. **What does a Trivy image scan examine?** It inventories the image and can check operating-system and application packages for known vulnerabilities. Its findings depend on scan settings and the vulnerability database.
55. **How is the audit write endpoint guarded?** It verifies an environment-provided shared key before writing an event. The deployment topology keeps the audit service behind a private network boundary.
56. **Does CORS authenticate a client?** CORS controls browser access to cross-origin resources. Service authentication and authorization require separate server-side checks.
57. **Why use structured logs?** Named fields such as route, method, status and duration can be queried consistently. AccountOps logs route templates and avoids customer request bodies and credentials.
58. **What is the difference between a counter, gauge and histogram?** A counter accumulates events, a gauge can rise or fall, and a histogram stores observations across buckets so distributions and quantiles can be estimated.
59. **How do Prometheus and Grafana work together?** Prometheus scrapes and stores metrics. Grafana queries those metrics and displays panels. In AccountOps the application exposition was exercised and the scraping and dashboard configuration was supplied.
60. **What are the four golden signals?** Latency, traffic, errors and saturation. Evaluate the signals together because traffic changes can affect both latency and error counts.
61. **What is the difference between metrics, logs and traces?** Metrics aggregate measurements, logs record individual events, and traces show the path of a request across components.
62. **Which AccountOps results were independently observed?** The UI build, six DOM workflow checks, ASGI API behavior, SQLite persistence, separate Activity process, tests, line coverage and metric output were observed. Native socket binding, browser launch, container deployment and cluster preflight attempts are documented in the evidence.

63. **Why does an identical normalized PUT leave the audit stream unchanged?** PUT describes the desired resource representation. AccountOps compares validated fields with the stored values. If they are identical, the operation returns the existing representation with its original timestamp and avoids duplicating the audit event.
64. **What does the JSDOM integration test establish?** It ran the built React bundle, changed controls and waited for DOM updates sourced from both real backend services. The test connected fetch calls through a pipe and ASGI transport. Playwright is the separate check for visual browser behavior and the network deployment.
