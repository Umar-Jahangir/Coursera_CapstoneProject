# Presentation speaker notes

IBM DevOps and Software Engineering Professional Certificate · 68 slides

## 01. IBM DevOps and Software Engineering Professional Certificate

Introduce the 15-course IBM Professional Certificate offered through Coursera and the independent AccountOps capstone demonstration. The original supplied certificates identify Umar Jahangir. Institutional details remain editable because the enrollment number, department, institution and academic year were not established by the credential evidence. The supplied reference deck guided the course-by-course progression and is separate from the evidence used here.

## 02. Program overview

IBM's practitioner-oriented curriculum begins with delivery culture and introduces progressively more concrete engineering activities. The final course combines sprint planning, a RESTful microservice, test-first development, CI, service security, Kubernetes and delivery automation. The supplied credentials document program completion. The AccountOps implementation and verification record describe separate local work.

## 03. Complete curriculum roadmap

The columns follow the sequencing in Coursera's current public IBM curriculum. The first five establish DevOps, cloud, Agile, engineering and collaborative Git. Courses six through ten cover Linux, Python, Flask and cloud-native services. The last five cover delivery quality and the synthesis capstone. The individual course slides follow this sequence.

## 04. Technologies and methods

The program includes tools for the full delivery lifecycle. Flask appears in IBM's application and capstone courses. The local project uses FastAPI for typed endpoints and generated OpenAPI. The architecture and evidence slides say which named tools were actually exercised.

## 05. DevOps lifecycle and learning approach

Each delivery cycle starts with a prioritized requirement. Source control records the change. Automated quality gates establish whether the artifact is releasable. Deployment verification checks the running result. Metrics and logs feed the next planning decision. For AccountOps the plan, code, executable checks and runtime evidence are reproducible local artifacts. The release stages that require Docker and Kubernetes remain clearly identified.

## 06. Introduction to DevOps

Shared responsibility and shorter feedback cycles.
Official planning and scope: https://www.coursera.org/learn/intro-to-devops
1. Overview of DevOps
Define DevOps and its cultural foundations. Relate collaboration and shared ownership to the delivery lifecycle. A feature team follows its change through release and operation.
2. Thinking DevOps
Work in small batches with automation and feedback. Explain how CI, delivery automation and infrastructure as code reduce variation. Run the same quality gates for every change.
3. Working DevOps
Build resilient cloud-native systems with engineering practices. Connect automated tests, microservices and recovery to production operations. Treat retry behavior as part of the service design.
4. Organizing for DevOps
Design cross-functional teams and shared responsibilities. Explain how reducing handoffs changes ownership and incident response. Developers and operators review service health together.
5. Measuring DevOps
Measure delivery flow, reliability and culture. Choose delivery metrics and explain why one measure alone can distort incentives. Pair release frequency with failure and recovery indicators.
6. Case Studies and Final Exam
Apply concepts to adoption, organization and social coding cases. Justify a delivery improvement given a team scenario. Recommend a small reversible workflow change and define how to measure it.
Published practice — Compare case scenarios on team design and collaborative coding.
Industry application — Software delivery teams use small releases and shared operational ownership to improve reliability.
AccountOps connection — Use backlog, gated builds and telemetry to shorten the path from a change to feedback.

## 07. Introduction to DevOps

Shared responsibility and shorter feedback cycles.
Official planning and scope: https://www.coursera.org/learn/intro-to-devops
Published learning outcomes
Relate collaboration and shared ownership to the delivery lifecycle.
Explain how CI, delivery automation and infrastructure as code reduce variation.
Connect automated tests, microservices and recovery to production operations.
Explain how reducing handoffs changes ownership and incident response.
Choose delivery metrics and explain why one measure alone can distort incentives.
Justify a delivery improvement given a team scenario.
Published practice — Compare case scenarios on team design and collaborative coding.
Industry application — Software delivery teams use small releases and shared operational ownership to improve reliability.
AccountOps connection — Use backlog, gated builds and telemetry to shorten the path from a change to feedback.

## 08. Introduction to DevOps

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-08-18. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/3484KM838J7T

## 09. Introduction to Cloud Computing

Cloud services and deployment responsibility.
Official planning and scope: https://www.coursera.org/learn/introduction-to-cloud
1. Overview of Cloud Computing
Explain cloud characteristics, benefits and common providers. Describe on-demand provisioning, elasticity and measured use. Scale capacity when usage changes instead of buying fixed capacity in advance.
2. Cloud Computing Models
Compare service layers and deployment models. Identify responsibility shifts across IaaS, PaaS and SaaS, and public, private and hybrid options. A managed database removes host maintenance while retaining schema responsibility.
3. Components of Cloud Computing
Identify VMs, containers, networking and cloud storage. Differentiate virtual servers, network boundaries and object, block and file storage. Choose object storage for exported artifacts and a database for transactional data.
4. Emergent Trends and Practices
Describe cloud-native modernization and newer operating patterns. Explain the roles of containers, microservices, serverless and multicloud. Separate a capability that changes independently before moving it to managed compute.
5. Cloud Security, Monitoring, Case Studies, Jobs
Introduce monitoring, security and career responsibilities. Explain shared security responsibility and why cloud assets need monitoring. Track health and access across infrastructure and application layers.
6. Final Project and Assignment
Complete a cloud-storage project and assignment. Create a storage resource and demonstrate basic object operations. Store a generated artifact as an object for retrieval by identifier.
Published practice — Provision and use cloud object storage in the course project.
Industry application — Infrastructure teams choose service and deployment models by control, operational load and data needs.
AccountOps connection — Treat account persistence, metrics and compute as separate infrastructure concerns.

## 10. Introduction to Cloud Computing

Cloud services and deployment responsibility.
Official planning and scope: https://www.coursera.org/learn/introduction-to-cloud
Published learning outcomes
Describe on-demand provisioning, elasticity and measured use.
Identify responsibility shifts across IaaS, PaaS and SaaS, and public, private and hybrid options.
Differentiate virtual servers, network boundaries and object, block and file storage.
Explain the roles of containers, microservices, serverless and multicloud.
Explain shared security responsibility and why cloud assets need monitoring.
Create a storage resource and demonstrate basic object operations.
Published practice — Provision and use cloud object storage in the course project.
Industry application — Infrastructure teams choose service and deployment models by control, operational load and data needs.
AccountOps connection — Treat account persistence, metrics and compute as separate infrastructure concerns.

## 11. Introduction to Cloud Computing

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-08-18. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/300W18COEGZ1

## 12. Introduction to Agile Development and Scrum

Iterative planning and daily Scrum execution.
Official planning and scope: https://www.coursera.org/learn/agile-development-and-scrum
1. Introduction to Agile and Scrum
Explain Agile practices, Scrum roles, events and artifacts. Distinguish the product backlog, sprint backlog and increment. Use sprint reviews to examine what was delivered against acceptance criteria.
2. Agile Planning
Turn requirements into estimated, ordered user stories. Refine a backlog and select work toward a sprint goal. Capture registration, duplicate handling and validation as a single testable story.
3. Daily Execution
Execute a sprint using workflow and progress measures. Move stories through a board and interpret burndown and closure activities. Move an item to verified only when its acceptance test passes.
4. Final Project - Create an Agile Plan with ZenHub or Github Projects
Create a complete Agile plan with the course board tools. Demonstrate issue organization, sprint planning and review in a shared board. Link story acceptance conditions to evidence a reviewer can inspect.
Published practice — Create an issue template, prioritize a backlog, plan a sprint and move stories through a board.
Industry application — Delivery teams turn ambiguous needs into verifiable increments and review progress frequently.
AccountOps connection — AccountOps tracks seven stories, estimates and acceptance conditions across six milestones.

## 13. Introduction to Agile Development and Scrum

Iterative planning and daily Scrum execution.
Official planning and scope: https://www.coursera.org/learn/agile-development-and-scrum
Published learning outcomes
Distinguish the product backlog, sprint backlog and increment.
Refine a backlog and select work toward a sprint goal.
Move stories through a board and interpret burndown and closure activities.
Demonstrate issue organization, sprint planning and review in a shared board.
Published practice — Create an issue template, prioritize a backlog, plan a sprint and move stories through a board.
Industry application — Delivery teams turn ambiguous needs into verifiable increments and review progress frequently.
AccountOps connection — AccountOps tracks seven stories, estimates and acceptance conditions across six milestones.

## 14. Introduction to Agile Development and Scrum

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-09-01. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/5Z5V2O8O7NLU

## 15. Introduction to Software Engineering

From requirements to maintained software.
Official planning and scope: https://www.coursera.org/learn/introduction-to-software-engineering
1. The Software Development Lifecycle
Describe lifecycle activities, requirements and development methods. Distinguish functional requirements from quality constraints. Treat durable audit delivery as a quality constraint alongside visible CRUD features.
2. Introduction to Software Development
Introduce development roles, web stacks and tooling. Explain how editors, runtimes, source control and browser components fit together. Use a local IDE to inspect a failing test and its application code.
3. Basics of Programming
Compare languages and fundamental constructs. Use control flow, functions and basic programming structures. Encapsulate email normalization in an explicit input validator.
4. Software Architecture, Design, and Patterns
Survey architectures, design conventions and patterns. Explain how components and interfaces separate responsibilities. Draw boundaries between browser, account service, persistence and activity service.
5. Job Opportunities and Skillsets in Software Engineering
Survey technical and collaborative career skills. Identify development, testing and operations roles and their responsibilities. Connect architecture decisions and evidence writing to cross-functional engineering work.
6. Final Quiz and Final Project
Consolidate engineering concepts in a final assessment and project. Apply development tools and explain design and implementation choices. Present a runnable artifact and reproducible verification steps.
Published practice — Use an IDE, compare basic programs across languages and complete a software engineering project.
Industry application — Engineering teams manage change across requirements, design, testing, deployment and maintenance.
AccountOps connection — Trace AccountOps stories into API contracts, implementation and evidence.

## 16. Introduction to Software Engineering

From requirements to maintained software.
Official planning and scope: https://www.coursera.org/learn/introduction-to-software-engineering
Published learning outcomes
Distinguish functional requirements from quality constraints.
Explain how editors, runtimes, source control and browser components fit together.
Use control flow, functions and basic programming structures.
Explain how components and interfaces separate responsibilities.
Identify development, testing and operations roles and their responsibilities.
Apply development tools and explain design and implementation choices.
Published practice — Use an IDE, compare basic programs across languages and complete a software engineering project.
Industry application — Engineering teams manage change across requirements, design, testing, deployment and maintenance.
AccountOps connection — Trace AccountOps stories into API contracts, implementation and evidence.

## 17. Introduction to Software Engineering

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-09-14. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/6GI9OZB674YP

## 18. Getting Started with Git and GitHub

Distributed version control and collaboration.
Official planning and scope: https://www.coursera.org/learn/getting-started-with-git-and-github
1. Git and GitHub Fundamentals
Explain repositories, version control and collaboration on GitHub. Create a repository and describe branches, pull requests and merge operations. Review a change in a branch before integrating it.
2. Git Commands and Managing GitHub Projects
Practice Git commands and repository collaboration workflows. Explain clone versus fork and use staging, commits, push and pull. A clone creates a local copy while a fork gives the contributor a remote workspace.
3. Final Project and Assessment
Demonstrate Git collaboration through UI and CLI activities. Execute and describe a small change from branch to merge. Keep the commit intention specific enough for someone else to review.
4. [Optional] Working with GitHub from Your Windows Desktop
Configure Git Bash and SSH for desktop use. Identify how authenticated Git transport relates to desktop setup. Use a supported SSH identity for private organization repositories.
Published practice — Create repositories, branch and merge in the UI and CLI, and practice cloning and forking.
Industry application — Teams review and trace changes before integrating shared code.
AccountOps connection — Use a local commit history to preserve real milestones and the initial failing contract.

## 19. Getting Started with Git and GitHub

Distributed version control and collaboration.
Official planning and scope: https://www.coursera.org/learn/getting-started-with-git-and-github
Published learning outcomes
Create a repository and describe branches, pull requests and merge operations.
Explain clone versus fork and use staging, commits, push and pull.
Execute and describe a small change from branch to merge.
Identify how authenticated Git transport relates to desktop setup.
Published practice — Create repositories, branch and merge in the UI and CLI, and practice cloning and forking.
Industry application — Teams review and trace changes before integrating shared code.
AccountOps connection — Use a local commit history to preserve real milestones and the initial failing contract.

## 20. Getting Started with Git and GitHub

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-09-15. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/AWHL9JP8KNFB

## 21. Hands-on Introduction to Linux Commands and Shell Scripting

Linux tooling and repeatable shell automation.
Official planning and scope: https://www.coursera.org/learn/hands-on-introduction-to-linux-commands-and-shell-scripting
1. Introduction to Linux
Identify Linux layers, distributions and command-line tooling. Navigate a terminal and modify text using a supported editor. Inspect configuration in a headless development environment.
2. Introduction to Linux Commands
Use file, permission, networking, archive and text commands. Compose commands through pipes and redirect output to a file. Capture structured service logs and inspect selected records from the shell.
3. Introduction to Shell Scripting
Implement scripts using variables, control and scheduling. Explain how arguments, exit codes and cron support automation. Have a script return a nonzero code when a release prerequisite is absent.
4. Final Project and Final Exam
Build and assess a weather-data automation exercise. Collect, transform and schedule recurring data retrieval. Record observations with timestamps so results can be reproduced.
Published practice — Work with files, permissions and text, schedule a job, and build a weather-data script.
Industry application — Linux tooling supports repeatable service operations and diagnosis.
AccountOps connection — Shell scripts coordinate processes, smoke tests and local release stages.

## 22. Hands-on Introduction to Linux Commands and Shell Scripting

Linux tooling and repeatable shell automation.
Official planning and scope: https://www.coursera.org/learn/hands-on-introduction-to-linux-commands-and-shell-scripting
Published learning outcomes
Navigate a terminal and modify text using a supported editor.
Compose commands through pipes and redirect output to a file.
Explain how arguments, exit codes and cron support automation.
Collect, transform and schedule recurring data retrieval.
Published practice — Work with files, permissions and text, schedule a job, and build a weather-data script.
Industry application — Linux tooling supports repeatable service operations and diagnosis.
AccountOps connection — Shell scripts coordinate processes, smoke tests and local release stages.

## 23. Hands-on Introduction to Linux Commands and Shell Scripting

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-21. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/IP3I09Q2UO1V

## 24. Python for Data Science & AI: Hands-On Development

Python fundamentals, data tools and HTTP collection.
Official planning and scope: https://www.coursera.org/learn/python-for-applied-data-science-ai
1. Python Basics
Use numbers, variables, expressions and strings. Select a type and manipulate common values. Normalize an input string before storing it.
2. Python Data Structures
Work with tuples, lists, dictionaries and sets. Select a suitable collection by ordering, lookup and mutability. Represent a JSON account as key-value fields.
3. Python Programming Fundamentals
Use conditions, loops, functions, exceptions and classes. Structure reusable logic and handle errors at clear boundaries. Catch duplicate persistence failures and report a conflict.
4. Working with Data in Python
Read and write files and operate on dataframes and arrays. Explain how pandas and NumPy support structured transformations. Inspect a tabular extract for trends before building a report.
5. APIs and Data Collection
Collect data from APIs, web pages and file formats. Parse JSON responses, handle request errors and separate data extraction from processing. Validate status and payload before using an API response.
Published practice — Run notebook exercises on collections, control flow, files, arrays, dataframes and APIs.
Industry application — Python connects service automation, data analysis and application development.
AccountOps connection — AccountOps uses Python types, validation, collections, exceptions and JSON contracts.

## 25. Python for Data Science & AI: Hands-On Development

Python fundamentals, data tools and HTTP collection.
Official planning and scope: https://www.coursera.org/learn/python-for-applied-data-science-ai
Published learning outcomes
Select a type and manipulate common values.
Select a suitable collection by ordering, lookup and mutability.
Structure reusable logic and handle errors at clear boundaries.
Explain how pandas and NumPy support structured transformations.
Parse JSON responses, handle request errors and separate data extraction from processing.
Published practice — Run notebook exercises on collections, control flow, files, arrays, dataframes and APIs.
Industry application — Python connects service automation, data analysis and application development.
AccountOps connection — AccountOps uses Python types, validation, collections, exceptions and JSON contracts.

## 26. Python for Data Science & AI: Hands-On Development

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-11-07. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/8IRF6M1W7SGM

## 27. Build & Deploy AI Applications with Python & Flask

Python quality practices and Flask web delivery.
Official planning and scope: https://www.coursera.org/learn/python-project-for-ai-application-development
1. Python Coding Practices and Packaging Concepts
Organize code and apply unit testing and static checks. Package a Python module and evaluate code quality with a repeatable check. Keep business rules in modules that can be exercised without a browser.
2. Web App Deployment using Flask
Build routes, pass request data and return structured errors. Explain how Flask connects HTTP methods, handlers and responses. Return explicit input errors to a form consumer.
3. Creating and Deploying an AI Application with Flask
Integrate emotion analysis with a Flask web interface. Explain the model invocation, response processing and deployment of the course app. Wrap an inference call behind a stable interface and validate empty input.
Published practice — Create Flask routes, test and package code, then implement an emotion detector.
Industry application — Web engineers expose application and model logic through a tested, documented HTTP interface.
AccountOps connection — AccountOps applies API contracts and code-quality controls using FastAPI.

## 28. Build & Deploy AI Applications with Python & Flask

Python quality practices and Flask web delivery.
Official planning and scope: https://www.coursera.org/learn/python-project-for-ai-application-development
Published learning outcomes
Package a Python module and evaluate code quality with a repeatable check.
Explain how Flask connects HTTP methods, handlers and responses.
Explain the model invocation, response processing and deployment of the course app.
Published practice — Create Flask routes, test and package code, then implement an emotion detector.
Industry application — Web engineers expose application and model logic through a tested, documented HTTP interface.
AccountOps connection — AccountOps applies API contracts and code-quality controls using FastAPI.

## 29. Build & Deploy AI Applications with Python & Flask

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-11-07. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/PKPWBG14LVYD

## 30. Introduction to Containers w/ Docker, Kubernetes & OpenShift

Building OCI images and operating Kubernetes workloads.
Official planning and scope: https://www.coursera.org/learn/ibm-containers-docker-kubernetes-openshift
1. Containers and Containerization
Explain container isolation, images and registry workflows. Build an image and distinguish a runnable container from its template. Ship application dependencies in one repeatable artifact.
2. Kubernetes Basics
Describe Pods, Deployments, Services and kubectl operations. Map common Kubernetes resources to execution, reconciliation and stable networking. Use a Service name to address a workload whose Pods can be replaced.
3. Managing Applications with Kubernetes
Manage rollout, scaling, autoscaling, configuration and secrets. Explain how health and configuration affect deployment behavior. Pass a service credential at deploy time and use readiness to gate traffic.
4. The Kubernetes Ecosystem: OpenShift, Istio, etc.
Compare OpenShift and ecosystem features such as Istio. Explain where a platform and mesh add operational capabilities. A mesh can apply shared traffic policies to service-to-service requests.
5. Final Assignment
Build and deploy a containerized guestbook application. Connect image publication, deployment and application verification. Use an actual route and response to confirm the workload is reachable.
Published practice — Build containers, explore objects, scale workloads and deploy a guestbook.
Industry application — Platform teams ship versioned images and declare runtime state through orchestrator resources.
AccountOps connection — AccountOps packages both services and provides Compose and Kind definitions.

## 31. Introduction to Containers w/ Docker, Kubernetes & OpenShift

Building OCI images and operating Kubernetes workloads.
Official planning and scope: https://www.coursera.org/learn/ibm-containers-docker-kubernetes-openshift
Published learning outcomes
Build an image and distinguish a runnable container from its template.
Map common Kubernetes resources to execution, reconciliation and stable networking.
Explain how health and configuration affect deployment behavior.
Explain where a platform and mesh add operational capabilities.
Connect image publication, deployment and application verification.
Published practice — Build containers, explore objects, scale workloads and deploy a guestbook.
Industry application — Platform teams ship versioned images and declare runtime state through orchestrator resources.
AccountOps connection — AccountOps packages both services and provides Compose and Kind definitions.

## 32. Introduction to Containers w/ Docker, Kubernetes & OpenShift

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-21. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/FWXPGUB8NXOT

## 33. Application Development using Microservices and Serverless

Service boundaries, API styles and managed execution.
Official planning and scope: https://www.coursera.org/learn/applications-development-microservices-serverless-openshift
1. Introduction to Microservices
Compare microservices to a single-process architecture. Identify benefits and costs of independent deployment and discrete data ownership. Use a separate activity service to isolate its write workload.
2. Web API Essentials: REST API and GraphQL
Develop REST endpoints and explore GraphQL schemas. Explain HTTP resource semantics and the role of OpenAPI documentation. Specify 201 for creation, 409 for an already-used email and 404 for missing data.
3. Serverless Overview
Introduce functions, events and managed container execution. Explain who operates infrastructure and how event-driven scaling works. Schedule an on-demand transformation on managed compute.
4. Create and Deploy Microservices using Serverless
Implement and deploy serverless microservices. Build and validate service endpoints using Code Engine or the Serverless Framework. Use a deploy artifact with explicit environment configuration.
5. Final Project
Integrate services in a product price-comparison application. Validate API composition and isolate failures across service calls. Aggregate provider response data into a well-defined client view.
6. Optional: OpenShift Essentials/Working with OpenShift and Istio
Explore optional OpenShift and Istio activities. Describe platform routing and service-mesh traffic management. Use weighted traffic to introduce a new workload version.
Published practice — Build CRUD APIs, generate documentation, deploy to Code Engine and build a price-comparison application.
Industry application — Independent services can evolve and scale by domain, with additional network and consistency trade-offs.
AccountOps connection — AccountOps separates customer writes from audit event persistence.

## 34. Application Development using Microservices and Serverless

Service boundaries, API styles and managed execution.
Official planning and scope: https://www.coursera.org/learn/applications-development-microservices-serverless-openshift
Published learning outcomes
Identify benefits and costs of independent deployment and discrete data ownership.
Explain HTTP resource semantics and the role of OpenAPI documentation.
Explain who operates infrastructure and how event-driven scaling works.
Build and validate service endpoints using Code Engine or the Serverless Framework.
Validate API composition and isolate failures across service calls.
Describe platform routing and service-mesh traffic management.
Published practice — Build CRUD APIs, generate documentation, deploy to Code Engine and build a price-comparison application.
Industry application — Independent services can evolve and scale by domain, with additional network and consistency trade-offs.
AccountOps connection — AccountOps separates customer writes from audit event persistence.

## 35. Application Development using Microservices and Serverless

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-21. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/W49BAUSCNUYY

## 36. Introduction to Test and Behavior Driven Development

Test-first delivery and executable behavior scenarios.
Official planning and scope: https://www.coursera.org/learn/test-and-behavior-driven-development-tdd-bdd
1. Introduction to Software Testing
Explain test levels, test types and automation. Select a test level that matches the failure under investigation. Use a contract test to isolate HTTP status behavior from browser rendering.
2. Test Driven Development
Apply the red, green and refactor workflow. Write assertions and fixtures and interpret basic coverage. Capture a failing create contract before implementing the route.
3. Advanced Methods for Test Driven Development
Use factories, fakes, mocks and advanced test techniques. Isolate dependencies and exercise error branches predictably. Simulate a temporarily unavailable audit service and confirm the event remains queued.
4. Behavior Driven Development
Describe BDD and express behavior through examples. Write a scenario that aligns developers and domain stakeholders. Given an active account, when deactivated, then it remains visible with inactive status.
5. Running Behave for Behavior Driven Development
Execute behavior scenarios with Behave and browser steps. Connect readable feature steps to automated verification. Map a scenario to actions such as creating and editing a record.
6. Final Project and Final Exam
Apply test techniques in the course project and exam. Combine API and behavior evidence to evaluate a release candidate. Use separate suites to show business behavior and transport integration.
Published practice — Write assertions and fixtures, then use coverage and Given/When/Then scenarios.
Industry application — Teams make requirements executable and gate releases on evidence.
AccountOps connection — AccountOps records Red and Green for PUT retries and verifies the workflow with unittest and JSDOM.

## 37. Introduction to Test and Behavior Driven Development

Test-first delivery and executable behavior scenarios.
Official planning and scope: https://www.coursera.org/learn/test-and-behavior-driven-development-tdd-bdd
Published learning outcomes
Select a test level that matches the failure under investigation.
Write assertions and fixtures and interpret basic coverage.
Isolate dependencies and exercise error branches predictably.
Write a scenario that aligns developers and domain stakeholders.
Connect readable feature steps to automated verification.
Combine API and behavior evidence to evaluate a release candidate.
Published practice — Write assertions and fixtures, then use coverage and Given/When/Then scenarios.
Industry application — Teams make requirements executable and gate releases on evidence.
AccountOps connection — AccountOps records Red and Green for PUT retries and verifies the workflow with unittest and JSDOM.

## 38. Introduction to Test and Behavior Driven Development

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-21. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/GPTKL444TQXO

## 39. Continuous Integration and Continuous Delivery (CI/CD)

Automating repeatable integration and delivery.
Official planning and scope: https://www.coursera.org/learn/continuous-integration-and-continuous-delivery-ci-cd
1. Introduction to CI/CD
Explain CI, delivery and deployment responsibilities. Identify where automated builds, tests and approval gates fit. Treat a build artifact as releasable once its gates pass.
2. Continuous Integration (CI)
Automate change validation and integration with CI tools. Describe triggers, jobs, dependencies and test evidence. Trigger a quality job on a pull request.
3. Continuous Delivery (CD)
Compose delivery tasks that promote changes to a runtime. Trace an image from build and validation to workload verification. Fail the deployment stage if readiness and smoke tests disagree.
4. DevOps and GitOps with OpenShift
Manage delivery using OpenShift and GitOps practices. Explain how a declared state and reconciler relate to version control. Review deployment changes as versioned configuration.
5. Final Exam and Final Project
Apply integration and delivery habits in a course project. Assemble a pipeline and interpret the execution outcome. Publish reports so reviewers can reproduce a failure.
Published practice — Configure GitHub Actions, author Tekton tasks, package an image and deploy through a pipeline.
Industry application — A pipeline makes checks, artifacts and release gates visible at each change.
AccountOps connection — AccountOps provides a local quality and release pipeline plus a configured GitHub workflow.

## 40. Continuous Integration and Continuous Delivery (CI/CD)

Automating repeatable integration and delivery.
Official planning and scope: https://www.coursera.org/learn/continuous-integration-and-continuous-delivery-ci-cd
Published learning outcomes
Identify where automated builds, tests and approval gates fit.
Describe triggers, jobs, dependencies and test evidence.
Trace an image from build and validation to workload verification.
Explain how a declared state and reconciler relate to version control.
Assemble a pipeline and interpret the execution outcome.
Published practice — Configure GitHub Actions, author Tekton tasks, package an image and deploy through a pipeline.
Industry application — A pipeline makes checks, artifacts and release gates visible at each change.
AccountOps connection — AccountOps provides a local quality and release pipeline plus a configured GitHub workflow.

## 41. Continuous Integration and Continuous Delivery (CI/CD)

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-25. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/OBN4FQMPDOIQ

## 42. Application Security for Developers and DevOps Professionals

Defensive controls across the delivery lifecycle.
Official planning and scope: https://www.coursera.org/learn/application-security-for-developers-devops
1. Introduction to Security for Application Development
Explain security principles, threat modeling and defense in depth. Relate confidentiality, integrity and availability to application design. Limit what the event service exposes and where its write credential is accepted.
2. Security Testing and Mitigation Strategies
Compare static, dynamic and dependency testing approaches. Choose complementary checks with different visibility into the system. Use source analysis for unsafe patterns and a separate dependency inventory scanner.
3. OWASP Application Security Risks
Identify OWASP web risk categories and mitigation principles. Explain why binding database parameters and escaping output reduce risk. Take untrusted account data through typed validation and bound ORM expressions.
4. Security Best Practices , Final Project, and Assessment
Apply secure development practices and remediation workflow. Interpret a scan finding, verify a correction and document remaining risk. Record which scanning stage ran and which risk categories remain unassessed.
Published practice — Practice defensive testing, secret handling, and scan-and-remediate exercises in the course sandbox.
Industry application — DevSecOps teams combine secure defaults with scoped checks and track residual risk.
AccountOps connection — AccountOps checks validation, headers, origin handling and internal write credentials.

## 43. Application Security for Developers and DevOps Professionals

Defensive controls across the delivery lifecycle.
Official planning and scope: https://www.coursera.org/learn/application-security-for-developers-devops
Published learning outcomes
Relate confidentiality, integrity and availability to application design.
Choose complementary checks with different visibility into the system.
Explain why binding database parameters and escaping output reduce risk.
Interpret a scan finding, verify a correction and document remaining risk.
Published practice — Practice defensive testing, secret handling, and scan-and-remediate exercises in the course sandbox.
Industry application — DevSecOps teams combine secure defaults with scoped checks and track residual risk.
AccountOps connection — AccountOps checks validation, headers, origin handling and internal write credentials.

## 44. Application Security for Developers and DevOps Professionals

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-04. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/DNA859M4XHO9

## 45. Monitoring and Observability for Development and DevOps

Operating services with telemetry and diagnosis.
Official planning and scope: https://www.coursera.org/learn/monitoring-and-observability-for-development-and-devops
1. Introduction to Monitoring for Applications
Introduce monitoring goals and the golden signals. Interpret latency, traffic, errors and saturation in context. Pair response latency with rate and failures before drawing conclusions.
2. Monitoring Systems and Techniques
Configure collection and dashboard visualization. Differentiate counters, gauges and histograms and query suitable aggregations. Compute per-service rate from monotonically increasing request counters.
3. Methodologies and Tools in Logging
Analyze structured and unstructured logs. Explain collection, parsing, filtering and correlation. Record route templates to support investigation without logging customer data.
4. Observability and Concepts
Explain observability, distributed tracing and sampling. Relate traces, metrics and logs to questions about unknown failure modes. Trace how one account mutation eventually becomes an activity event.
5. Final Project and Assessment
Monitor a course application and assess its telemetry. Build a monitoring view and interpret service behavior. Check whether slow downstream responses coincide with a change in traffic.
Published practice — Scrape and visualize metrics, parse HTTP logs, instrument traces and monitor Robotshop.
Industry application — Operations teams correlate telemetry signals to investigate service degradation.
AccountOps connection — AccountOps emits counters, a latency histogram and structured request logs.

## 46. Monitoring and Observability for Development and DevOps

Operating services with telemetry and diagnosis.
Official planning and scope: https://www.coursera.org/learn/monitoring-and-observability-for-development-and-devops
Published learning outcomes
Interpret latency, traffic, errors and saturation in context.
Differentiate counters, gauges and histograms and query suitable aggregations.
Explain collection, parsing, filtering and correlation.
Relate traces, metrics and logs to questions about unknown failure modes.
Build a monitoring view and interpret service behavior.
Published practice — Scrape and visualize metrics, parse HTTP logs, instrument traces and monitor Robotshop.
Industry application — Operations teams correlate telemetry signals to investigate service degradation.
AccountOps connection — AccountOps emits counters, a latency histogram and structured request logs.

## 47. Monitoring and Observability for Development and DevOps

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-04. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/G8ILUGEN8IX6

## 48. DevOps Capstone Project

Integrating planning, service development, security and release.
Official planning and scope: https://www.coursera.org/learn/devops-capstone-project
1. Create and Execute Sprint Plans
Create user stories and organize them into planned sprints. Prioritize work on a Kanban board and connect work items to acceptance conditions. AccountOps records seven stories and six milestone groups.
2. Develop a RESTful Service Using Test Driven Development (TDD)
Implement REST behavior through test-first iterations. Define CRUD contracts, verify failures and build toward the target coverage. Validate 201 creation, duplicate conflict and persistence through automated checks.
3. Add Continuous Integration (CI) and Security to a Repository
Automate verification and strengthen the service boundary. Start CI from a repository and incorporate secure service practices. Apply validation and record actual tool availability in the release gate.
4. Deploy Your Application to Kubernetes
Create images and deploy the application to Kubernetes. Describe Kubernetes manifests and verify deployment readiness. AccountOps includes Services, probes and PVCs for the two service stores.
5. Build an Automated CD DevOps Pipeline
Assemble automated continuous delivery. Connect tasks so a verified artifact is deployable through Tekton and OpenShift in the course. AccountOps implements the shell release path and defines a Tekton smoke task.
6. Final Submission and Evaluation
Prepare evidence for project submission and peer evaluation. Explain design choices and verify the complete delivery chain. Use the evidence manifest to trace each implementation claim.
7. Final Exam
Consolidate program concepts in a final examination. Integrate DevOps, engineering and platform concepts in a timed assessment. The viva document prepares students to explain the independent implementation.
Published practice — Plan sprints, implement a tested REST service, add CI and security, deploy to Kubernetes and build CD.
Industry application — A peer reviewer can independently examine a change from requirement through verification.
AccountOps connection — AccountOps mirrors the sequence with local planning, FastAPI, React, evidence-based testing and deployment configuration.

## 49. AccountOps

AccountOps is an independent implementation aligned with the IBM capstone. The operator can create and retrieve an account, update fields, search and filter records, and deactivate an account while preserving history. The delivery work makes changes measurable through contracts, source checks, automation and telemetry.

## 50. User stories and acceptance

AO-02 expects HTTP 201 for valid input and HTTP 409 for a duplicate normalized email. AO-03 combines search, state filtering and idempotent deactivation. AccountOps rejects bad input with HTTP 400. The outbox keeps audit intent during an audit outage. Nonfunctional criteria include bounded JSON bodies, separate data ownership, structured logs and reproducible verification.

## 51. Backlog and sprint workflow

Backlog.md was committed before the features were added. The column model defines how work moves from ready to done using observed tests. Infrastructure work remains configured or blocked according to local execution evidence. The points do not represent elapsed time or team velocity.

## 52. System architecture

The React browser uses same-origin HTTP to talk to the Account service. Account CRUD and outbox inserts share a transaction. The relay sends pending events to the independently runnable Activity service. That service compares its shared audit key and deduplicates by event ID. The account view proxies reads of delivered events. The local evidence substituted a pipe adapter for the network hop and ran a separate Activity process. Prometheus and Grafana are defined for the Compose profile.

## 53. Technology and data ownership

An account write produces an event in the same transaction. The worker reads pending events and forwards them through an internal HTTP endpoint. Delivery is at least once, while the Activity service deduplicates by event UUID. Local evidence used SQLite. The Compose topology defines PostgreSQL for each service. The Kubernetes profile uses isolated SQLite persistent volumes for a one-replica demonstration.

## 54. React dashboard and interface verification

The production React bundle ran under JSDOM. Browser fetch calls crossed a test pipe, then reached the real FastAPI endpoints. The Account service used a temporary SQLite store and the Activity service ran independently. The test verified live seeded dashboard totals, registration, directory search, edit, deactivation, activity, documentation and telemetry. JSDOM provides DOM behavior. The separate Playwright launch failed before a browser could render the UI.

## 55. Customer CRUD and activity

The ASGI smoke created a synthetic account, retrieved it by ID, changed its status to pending, located it in search and deactivated it. HTTP 201 confirms creation. The GET, PUT and DELETE response codes were 200. In the DOM scenario the user opened form fields, edited the company, changed the status, used a search filter and verified three delivered audit events. Supporting evidence is saved command output.

## 56. REST contract and execution

The implementation publishes OpenAPI JSON at /openapi.json and a same-origin reference view at /docs. The ASGI run observed nine documented paths and the DOM test confirmed that the reference renders the account path. The list and search routes accept pagination and a status filter. HTTP 400, 404, 409 and 503 are exercised by tests. The evidence is a saved-output excerpt from actual ASGI requests.

## 57. Persistent storage and query results

The database extract was produced by executing SELECT queries against the same persistent files used by the smoke. The separate database contains delivered events. The account ID in activity is a logical correlation, not a foreign key spanning databases. Each file has its own schema version. Compose PostgreSQL integration awaits a runnable Docker environment.

## 58. Local Git development history

The fresh local history records planning, reusable scaffold import, the failing retry contract, the fix, dependency locking and the DOM verification workflow. The older project history and evidence are excluded. The source ZIP includes tracked files, excluding Git state, runtime databases, dependency caches and private settings.

## 59. Test-driven development and coverage

The Red contract exercises one normalized retry after a real account update and fails because the retry changes updated_at. The Green run verifies that the timestamp stays stable and the audit stream contains a single update event. The final suite checks real SQLAlchemy persistence, validation, status totals, search, duplicates, readiness and audit retry. The standard-library tracer measures executable lines. Two lines handling an outbox database exception in the background worker remain unexecuted.

## 60. Continuous integration and delivery

The shell pipeline prepares source and dependencies, validates formatting and syntax, builds the frontend, gates tests and coverage, checks security, builds and scans the image, deploys Compose, runs smoke and browser checks, and verifies service status. Diagnostic mode exercised stages supported by the session. Its nonzero exit accurately reflects the blocked release stages. GitHub Actions was not executed remotely.

## 61. Security controls and scan scope

The scoped static check looks for selected dangerous execution and deserialization primitives and recognizable credential patterns in the backend. Automated cases verify request origin, limited JSON body size, content type, policy headers and rejected audit credentials. The findings are scoped to the checks actually executed. Dependency advisories and image CVEs remain unassessed. A public deployment would require user identity, authorization, network controls, TLS and rate limiting.

## 62. Containerization and Compose

The configuration was checked using docker compose config --quiet with temporary validation settings. docker compose up -d --build --wait could not connect to the Docker daemon, so no running container evidence was produced. The account port and monitoring ports are bound to loopback in the Compose specification.

## 63. Kubernetes deployment design

The deployment script checks Kind, kubectl and Docker, creates the local cluster where available, loads the image, provisions the Secret, performs server-side dry-run and awaits each rollout. The required binaries were absent and Docker access was denied. The manifest source is present, but no pods, services or actual Tekton run were observed. The configured Tekton task checks the existing deployment when run.

## 64. Monitoring and demonstrated results

The test workload added 30 account-list requests and queried the API's metric exposition and rolling summary. Counters are labeled with route templates, HTTP method and status to bound cardinality. The Prometheus configuration scrapes both services. The Grafana dashboard defines request count, rate, P95 histogram, server-error percentage and scrape availability. The run returned 49 observed requests, including 30 workload list requests and one expected 404. The 0.0% server error rate is scoped to this run and counts only 5xx responses. The Grafana and Prometheus runtimes remain unverified.

## 65. DevOps Capstone Project

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-10-29. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/YC2QXC9GOC6H

## 66. IBM DevOps and Software Engineering Professional Certificate

The supplied original Coursera PDF identifies Umar Jahangir and lists the credential dated 2026-11-07. The raster is a 250 dpi rendition of that original document. The preserved PDF and SHA-256 digest are in the certificate bundle. Use the verification link for issuer verification. Credential evidence documents Coursera completion. AccountOps execution claims use the separate evidence manifest. Verification URL: https://coursera.org/verify/professional-cert/6RQF0D77M2GZ

## 67. Combined skills and career relevance

The portfolio combines verified program completion with a separately evidenced local implementation. The completed work supports conversations about junior software engineering, quality engineering and DevOps roles. The strongest evidence is the account and audit workflow, automated tests, build and metric output. The DOM runner exercised the compiled React interface against both services. Browser rendering, third-party scans and platform deployment remain unverified.

## 68. Official sources and reproducibility

Use the IBM Coursera program and individual course pages as primary sources for curriculum terminology and module coverage. The full list of 15 course URLs and technical documentation appears in research/source_manifest.csv. The evidence manifest connects implementation claims to saved logs and commands. Each credential slide links to its issuer verification page.
