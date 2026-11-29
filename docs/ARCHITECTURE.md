# AutoPLM Twin architecture and module reference

This document describes the implementation at source checkpoint `c191032`, inspected on 2026-11-14.
It complements the historical root [ARCHITECTURE.md](../ARCHITECTURE.md), the
[project guide](PROJECT_GUIDE.md), and the [PDF guide](AutoPLM_Twin_Project_Guide.pdf).
All engineering examples are fictional. Configuration integrity, potential dependency exposure and
simulated behavior are distinct from physical compatibility, vehicle safety and engineering authorization.

## 1. System boundaries

AutoPLM Twin is a synchronous Python application with two independently hosted entry points:
FastAPI (`app.api:app`) and Streamlit (`dashboard/streamlit_app.py`). MongoDB is the persistent store.
NetworkX, deterministic validation and SimPy run inside the backend/domain modules. LangGraph coordinates
bounded mapping and investigation workflows; an optional LLM proposes structured data, never executable
transformations or authorization decisions. No background queue, OEM PLM connector, CAD solver or 3D engine
is implemented.

```mermaid
flowchart LR
    Visitor[Public visitor] --> PublicUI[Streamlit public workspace]
    PublicUI --> Snapshots[Packaged synthetic JSON and hashes]
    Visitor --> PublicAPI[FastAPI public sample routes]
    PublicAPI --> Snapshots
    Reviewer[Engineering reviewer] --> Login[Streamlit and Auth0 OIDC]
    Login -->|API-audience access token over HTTPS| API[FastAPI protected routes]
    API --> Auth[JWT validation and current reviewer grant]
    Auth --> Controls[Shared quotas and execution locks]
    Controls --> Migration[Migration service]
    Controls --> Investigation[Investigation and human review services]
    Migration --> Domain[Models, mapping, rules, twins and simulation]
    Investigation --> Domain
    Investigation --> Tools[Read-only evidence tools and optional LLM]
    Migration --> Repository[MongoDB repository]
    Investigation --> Repository
    Auth --> SecurityStore[MongoDB security collections]
    Controls --> SecurityStore
    Operator[Trusted provisioning host] --> SecurityStore
```

Public Streamlit browsing loads package resources directly; it does not call the backend. Private
workspaces use HTTP APIs. The vehicle workspace may run pure what-if/domain functions on copied records
already obtained through authenticated APIs; it does not write approved records or bypass server decisions.

## 2. Backend module catalog

### Contracts and source interpretation

| Module | Responsibility and principal interfaces | Inputs -> outputs / callers |
|---|---|---|
| `app/__init__.py` | Package marker; no application startup side effects. | Enables installed `app.*` imports. |
| `app/models.py` | Pydantic `Hardware`, `Software`, `Platform`, `Variant`, `MechanicalPart`, `Assembly`, `Bom`, `Change`, `Dataset`, lifecycle and `Finding` contracts. | Raw dictionaries -> typed canonical entities; shared by mapping, verification, service, mechanical and what-if modules. |
| `app/data.py` | Seeded `generate`, `inject` and `corrupt_legacy` synthetic fixtures and labeled faults for the two supported legacy schemas A/B. | Fleet/seed/schema -> legacy envelope, canonical Dataset and separate truth; CLI, tests, benchmarks and sample builder consume them. |
| `app/mapping.py` | `MappingPlan`, profiles, baseline mapping, model registry, allowlisted transforms and `validate_plan`. | Source fields and proposed mappings -> validated plans/canonical records. Transformation values are data, not Python code. |
| `app/source_adapters.py` | Independently implemented `normalize_source` reconciliation oracle for supported A/B contracts. | Original source rows/schema -> expected canonical records; migration and authoritative investigation loading use it independently of agent proposals. |

### Migration, engineering verification and twins

| Module | Responsibility and principal interfaces | Inputs -> outputs / callers |
|---|---|---|
| `app/agents.py` | `AgentState`, offline/live mapper providers and `mapping_graph`; bounded propose/validate/repair/review graph. | Entity records/profile/provider -> validated mapping state or review requirement; called by migration service. |
| `app/service.py` | `Upload`, source envelope and `MigrationService`: ingestion, idempotency, mapping decisions, `validate`, `promote`, repair decisions, simulation, recovery and reports. | Requests plus repository -> persisted jobs, findings, twins, publication and reports. Coordinates domain modules; does not replace their rules. |
| `app/repository.py` | `Repository`, canonical digests, MongoDB indexes, source/staging readers, publication manifest checks and audit insertion. | Database handles/documents -> integrity-checked records and append-only audit inserts; services and security store use it. |
| `app/verification.py` | Deterministic `verify`; duplicate identity, reference, compatibility, revision, interface, release, variant, dependency, BOM/effectivity and reconciliation findings. Delegates mechanical-specific checks. | Canonical records, optional reference and as-of date -> typed findings. Unknown compatibility fails closed. |
| `app/mechanical.py` | `verify_mechanical` and `build_mechanical_structure`; part/assembly/BOM/variant rules and applicable product structure. | Mechanical entities and explicit relationships -> findings and selected product structure; verifier and twin builder consume them. |
| `app/twin.py` | `build_twin`, `compare_twins`, `scenario_records`, `simulate`; selected-variant configuration snapshots, SHA-256 fingerprints, precise differences and fictional SimPy signal behavior. | Records/variant/scenario -> twin, differences or simulated trace. Existing ECU serialization/fingerprints are preserved. |
| `app/resolution.py` | `RepairAction`, `RepairPlan`, `propose` and `LLMRepairPlanner`; source-referenced restoration suggestions. | Staging, authoritative source and findings -> copied candidate and constrained repair explanation; service validates and requires a human decision. |

### Dependency and isolated change assessment

| Module | Responsibility and principal interfaces | Inputs -> outputs / callers |
|---|---|---|
| `app/impact_models.py` | Typed nodes, relationship kinds, explicit/derived origin, resolution, provenance, graph issues, traversal and impact-path models. | Graph/evidence data -> frozen, extra-forbidden contracts. |
| `app/dependencies.py` | `build_dependency_graph`, `EngineeringDependencyGraph` and `reverse_dependencies`; NetworkX MultiDiGraph, context-aware edges and deterministic bounded traversal. | Existing supported entities -> graph, diagnostics and explainable potential-exposure paths; investigation and what-if use it. |
| `app/what_if.py` | `EngineeringProposal`, whole-record add/replace/remove changes, `baseline_digest`, `assess`, `discard`. | Baseline plus proposal/digest -> isolated candidate, original/proposed findings, twin differences and impact reports, or stale/discarded status. No persistence/publication API is introduced. |

### Investigation and human review

| Module | Responsibility and principal interfaces | Inputs -> outputs / callers |
|---|---|---|
| `app/investigation.py` | Typed investigation/tool/evidence/citation/report contracts; `EngineeringTools`, offline/live investigators and `investigate` LangGraph workflow. Intent extraction, bounded deterministic tools, redundant-call suppression and citation-validated reasoning. | Request plus copied records -> findings, evidence/provenance, uncertainties, potential exposure and optionally validated LLM reasoning. No approved-record writes. |
| `app/investigation_service.py` | `InvestigationInput`, baseline context/response/error contracts and `InvestigationService`. Loads only approved, source-consistent publication; checks manifest, variant/component association and expected fingerprint. | Job ID/request/repository -> authoritative context and read-only investigation result; API/review service call it. |
| `app/investigation_review.py` | `ReviewInput`, stored report/decision/queue/history models and `InvestigationReviews`. Persists immutable report payloads and atomic terminal ACCEPT/REJECT decisions; mirrors audit events. | Authoritative result plus authenticated principal -> durable report, queue or decision history. Acceptance means consideration, not engineering approval. |
| `app/investigation_evaluation.py` | `score_investigation` and `evaluate_investigations`; synthetic tool, grounding, duplication and safety metrics. | Controlled synthetic cases/reports -> evaluation results. This is not empirical proof of live-model accuracy. |

### HTTP and security

| Module | Responsibility and principal interfaces | Inputs -> outputs / callers |
|---|---|---|
| `app/api.py` | FastAPI entry point, lifespan, typed routes and JSON/CSV/HTML exports; maps domain/service failures to sanitized responses. | HTTP requests -> public snapshots or protected operations; injects authenticated subjects instead of body-supplied actors. |
| `app/oidc_auth.py` | Shared `OIDCConfig` validation, trusted discovery/JWKS fetching, bounded key caching/rotation and independent RS256 access-token verification. | Backend environment or explicit frontend settings; signed token -> validated claims or failure. JWT checks stay server-side. |
| `app/review_auth.py` | `ReviewPrincipal`, bearer extraction, local SHA-256 credential registry, production OIDC authentication and `authorized_reviewer`. | Credential -> authenticated subject and fresh MongoDB role; new/unprovisioned identities have no engineering permission. |
| `app/security_store.py` | Secure MongoDB configuration guard; `SecurityStore` policy/grant/index/slot checks, shared quotas, locks, operator initialization and grants/revocation. | Verified identity/security metadata -> authorization/control decisions. Runtime does not provision policy/grants/slots. |
| `app/execution_security.py` | `RequestSizeLimit`, `engineering_operation`, `engineering_decision`; request/media-type inspection, LLM-disable enforcement, execution budgets, shared quotas/locks. | Authenticated requests -> bounded execution or 4xx/503 failure; preserves cached downstream request bodies. |
| `app/startup_diagnostics.py` | `startup_stage` context manager using `autoplm.security`. | Failed constant stage -> stage/exception-class log only; original failure propagates. No exception text or credential values logged. |
| `app/public_samples.py` | Strict public projection models, catalog/sample loaders and artifact hashing. | Known packaged sample ID -> allowlisted synthetic snapshot; no MongoDB fallback or arbitrary file/database lookup. |

### Tooling

| Module | Responsibility and callers |
|---|---|
| `app/cli.py` | Installed `autoplm` entry point: generate/inject/benchmark/simulate/migrate/recover and JSON writing. A trusted-host tool, not an authenticated public API. Database commands require appropriately protected operator/runtime configuration. |
| `app/benchmark.py` | Synthetic paired mapping/domain fault experiments and `score`/`run_benchmark`. Produces measured results; does not substitute for production capacity or vehicle validation. |

## 3. Frontend modules and assets

| Module/asset | Responsibility and data flow |
|---|---|
| `dashboard/__init__.py` | Package marker so editable/wheel installations can import dashboard modules. |
| `dashboard/streamlit_app.py` | Main navigation, summary/migration/compatibility/twin/vehicle/investigation/simulation/agent-review/benchmark/audit workspaces, API calls and authoritative role-based visibility. Only public/reviewer-access navigation is shown without reviewer authorization. |
| `dashboard/reviewer_login.py` | Secret-first API URL loading with local fallback; validates protected Auth0 settings through the shared OIDC validator; initiates hosted login, extracts access token, clears private state and logs out. Never infers roles from email/profile/body fields. |
| `dashboard/public_workspace.py` | Renders packaged catalog, migration/twin summaries, evidence and provenance; calls public loaders directly, not the backend. |
| `dashboard/investigation_workspace.py` | HTTP adapter, typed-response validation, report explorer, approved baseline selection, authenticated review queue and explicit confirmed decisions/history. Backend remains authoritative. |
| `dashboard/vehicle.py` | Presentation-only `vehicle_view`, membership/revision adapters and `vehicle_svg`; maps real twin members and assessment results to component details and colors, not new compatibility rules. |
| `dashboard/vehicle_workspace.py` | Streamlit variant/component/original/proposed controls and imported in-memory proposal state; invokes pure assessment and vehicle adapters on copied records. No approved-record publication. |
| `dashboard/vehicle_component/index.html` | Streamlit custom component that hosts/selects SVG regions and sends the selected identifier back to Python. Unsupported regions are not invented engineering records. |
| `dashboard/theme.css` | Light dashboard typography, cards, spacing and navigation styling. |

API URL precedence is protected Streamlit secret, then existing environment, then `http://localhost:8000`.
Hosted login derives issuer from auth0.server_metadata_url, audience from authorize_params and client ID
from auth0.client_id. Streamlit forwards only the exposed access token; FastAPI independently verifies it.
Backend OIDC environment values must match the frontend/client/provider settings.

## 4. Scripts, configuration and repository assets

| File/directory | Purpose / side effects |
|---|---|
| `scripts/manage_reviewers.py` | Trusted-host initialize/grant/revoke/exact-owner lock recovery, separate provisioning URI and sanitized error metadata. Can change security metadata and append audits; never run casually against production. |
| `scripts/build_public_samples.py` | Rebuilds two curated public snapshots exclusively from synthetic generation plus deterministic services; no production database export. |
| `scripts/build_evidence.py` | Rebuilds synthetic examples, scenarios, benchmark evidence, file inventory and requirements-lock.txt from the active environment. A regeneration/development tool with checked-in file side effects, not required setup. |
| `scripts/check.py` | Runs Ruff, its historical four-module Mypy selection and pytest; writes measured check output. For current full-source checks use the commands in the project guide/CI. |
| `app/public_data/` | Versioned public catalog and two canonical hashed synthetic samples; independent of private MongoDB. |
| `data/synthetic/`, `data/ground_truth/` | Synthetic legacy inputs, canonical truth and fault labels. Ground-truth labels are not fed to mapping agents. |
| `config/atlas/` | Explicit collection-scoped runtime/operator custom-role JSON; no credentials or database-wide readWrite. |
| `configs/demo.json` | Example settings only; not automatically loaded as an execution configuration. |
| `pyproject.toml`, `requirements*.txt`, `.python-version` | Packaging/contracts, locked deployment/test installation, editable app/dashboard discovery, assets and Python 3.13 runtime choice. |
| `.streamlit/config.toml`, `.streamlit/secrets.example.toml`, `.env.example` | Theme and placeholder configuration references. Never commit populated secrets. The app does not automatically load .env files. |
| `render.yaml`, `docker-compose.yml` | Native hosted API Blueprint vs local loopback MongoDB development service; local unauthenticated Compose settings are not production settings. |
| `.github/workflows/ci.yml` | Ubuntu locked install/import/assets checks, full-source Ruff/Mypy, unit suite, isolated real MongoDB integration, synthetic benchmark and evidence upload. |
| `tests/unit/`, `tests/integration/`, `tests/live/` | Pure/mocked and UI/API regressions; disposable real MongoDB tests; explicitly opt-in live LLM test. |
| `benchmarks/`, `artifacts/`, `docs/` | Recorded synthetic evidence, ignored local runs/screenshots/profiles, and public technical documentation. Artifacts are not application persistence. |

## 5. Migration data flow and publication boundary

1. API or trusted CLI accepts a supported synthetic source envelope. The migration service derives an
   idempotent job identity and captures original rows/digests in source_records.
2. agents.mapping_graph profiles entity rows and produces a MappingPlan. mapping.validate_plan checks all
   source fields/rows, types, units and allowed transforms. Unresolved semantics enter human mapping review.
3. Validated transforms produce typed canonical records in staging_records; original sources remain retained.
4. source_adapters.normalize_source independently constructs expected records. validate checks record/source
   association, reconciliation, verification findings and selected source/target twins. Twins/findings persist.
5. A job passes only with no blocking engineering findings or twin differences. Cached status alone is not
   permission to publish. Compatible software still must meet the exact expected source comparison; there is
   no general allowance for target-only version drift.
6. An authenticated reviewer explicitly approves promotion. service.promote checks staging digest and calls
   validate(job_id, persist=False), acquires the compare-and-set job lock, upserts publication copies, verifies
   their digest/count, inserts the authorization audit and commits the approved manifest.
7. approved_records checks status, source provenance and the manifest. Partially copied records are not an
   approved baseline. Failed promotion restores the uncommitted job state; it does not delete audit history.

```mermaid
flowchart TD
    Source[Legacy source] --> Capture[Source rows and digest]
    Capture --> Plan[Profile and bounded mapping graph]
    Plan --> Review{Plan valid?}
    Review -->|No| Human[Human mapping decision]
    Human --> Plan
    Review -->|Yes| Stage[Typed staging records]
    Capture --> Oracle[Independent source adapter]
    Stage --> Validate[Reconciliation and engineering verification]
    Oracle --> Validate
    Validate --> Twins[Source versus target twins]
    Twins --> Gate{No findings or differences?}
    Gate -->|No| Rejected[Rejected or repair review]
    Gate -->|Yes| Verified[Verified job]
    Verified --> Approve[Authenticated explicit promotion]
    Approve --> Fresh[Fresh validation and staging digest]
    Fresh --> Copy[Copy and verify entity publication]
    Copy --> Manifest[Audit and approved manifest]
```

Job states include running, mapping_review, verified, rejected, failed, promoting, repairing and approved.
Human mapping/repair decisions return work to deterministic validation; they do not bypass it. Recovery is
an explicit trusted-operator operation for confirmed stopped workers, not a lease that automatically expires.

## 6. Dependency, twin and what-if flow

Graph edges point **dependent -> dependency**. For example, a variant installs hardware and configures
software, an assembly contains a child, and software requires another entity. MultiDiGraph keeps multiple
relationships between the same nodes, each with origin, source field/BOM edge and contextual provenance.
Only declared propagating relationship kinds participate by default. Reverse traversal finds dependents,
retains variant context, sorts deterministically, bounds depth/entities, and reports truncation/ambiguity/
dangling references/cycles. It does not infer compatibility from connectivity.

build_twin constructs the selected variant's ECU nodes, software assignments, platform, relevant changes,
BOMs and optional mechanical product_structure. Canonical snapshots yield SHA-256 fingerprints; comparison
also examines contents and returns precise difference paths and added/removed members. Mechanical rules
remain separate from electronic rules. SimPy traces are fictional signal/state/timing behavior, not physics.

what_if.assess deep-copies and validates the baseline, checks its digest, applies typed whole-record changes
to an isolated candidate and separately verifies/builds/compares both sides. It traverses both dependency
graphs for changed records and emits potential-only impact reports. A stale digest blocks assessment;
discard returns a copy without candidate/evaluation payload. Proposals and assessments are in memory/session
state: no proposal persistence, automatic application, approval or publication is implemented.

## 7. Investigation, evidence and review flow

```mermaid
sequenceDiagram
    participant UI as Reviewer workspace
    participant API as FastAPI
    participant Auth as JWT and reviewer grant
    participant Baseline as InvestigationService
    participant Agent as Investigation graph
    participant DB as MongoDB
    UI->>API: Request with access token, job and variant
    API->>Auth: Verify JWT, grant and execution budgets
    API->>Baseline: Load approved publication
    Baseline->>DB: Verify source and publication manifest
    Baseline->>Agent: Copied records and verified context
    Agent->>Agent: Extract, plan, deterministic tools, cite evidence
    Agent-->>API: Findings, exposure, reasoning and uncertainties
    API->>DB: Persist report if report-creation route used
    API-->>UI: Typed report with baseline fingerprint
    UI->>API: Confirmed ACCEPT or REJECT with comments
    API->>Auth: Fresh reviewer authorization
    API->>DB: Atomic pending-to-terminal decision and audit mirror
    API-->>UI: Persistent decision history
```

The direct investigation route returns a read-only result; the investigation-reports creation route also
stores it. Baseline loading requires approved/source-equivalent records and a valid selected variant/component.
Tools retrieve actual records, dependencies, verification, twins and supported assessments; attempts/outcomes
and evidence IDs are retained. Repeated definitive-missing lookups are suppressed; provider failures are not
silently treated as missing identifiers. Synthesis must cite existing evidence and cannot reclassify exposure
as incompatibility. A failed/missing reasoning stage is disclosed rather than fabricated.

investigation_reports stores the immutable report plus decisions in one document. A conditional atomic
update accepts only the pending, unchanged report; duplicate/conflicting decisions are rejected. Embedded
decision history is canonical even if the central audit mirror fails, and mirror status is reported. ACCEPT
means the recommendation may receive further engineering consideration; it cannot promote or apply changes.

## 8. Persistence, authentication and operations

| Persistence group | Collections |
|---|---|
| Migration work | source_records, staging_records, schema_mappings, twin_snapshots, migration_jobs, validation_results |
| Publication | ecu_hardware, ecu_software, vehicle_platforms, vehicle_variants, engineering_boms, engineering_changes, mechanical_parts, assemblies |
| Evidence/history | audit_events, simulation_runs, repair_proposals, investigation_reports |
| Shared security | reviewer_grants, security_policy, security_quotas, security_locks |

MongoDB has 22 application collections. Unique source/staging keys and publication identities prevent
duplicate storage; grant identity and quota TTL indexes support shared controls. Runtime and operator users
have separate collection-level privileges. Runtime cannot update reviewer_grants/security_policy or update/
delete audit_events. Operator policy initialization inserts rather than overwrites an existing policy.
See [cloud runbook](CLOUD_DEPLOYMENT_RUNBOOK.md) for exact indexes and role JSON; this document is not a
replacement for authenticated Atlas permission acceptance or backup/restore procedures.

Production/staging startup validates environment, OIDC settings/discovery/JWKS, authenticated verified-TLS
MongoDB, policy, indexes/locks and startup quota writes. A failed check logs only constant stage/exception
class and prevents startup with a generic RuntimeError. Local mode is a development boundary, not a hosted
fallback. `/health` is liveness; `/ready` checks database access but not every grant/permission.

Hosted API access uses RS256, trusted issuer-derived keys, fixed issuer/audience/client/scope checks, expiry
and maximum token lifetime. Engineering authorization is a fresh issuer/subject grant lookup, not email or
profile roles. Request budgets/locks are durable shared metadata; stale held locks require verified recovery.
Streamlit uses HTTPS server-to-server requests, no token-bearing redirects and no browser CORS workaround.

## 9. Verified status and limitations

The preceding release verification recorded 735 passed tests including 12 real local MongoDB cases; one
live-provider smoke test skipped without configured credentials. Ruff, Mypy across 39 modules and CI passed.
Those are recorded prior results, not tests rerun to write this document. The public hosted dashboard/API
were verified; hosted reviewer login showed unconfigured and still needs account-owner configuration and
acceptance. See [demonstration status](DEMONSTRATION_STATUS.md) for exact evidence.

Known limits: synthetic A/B adapters, fixed default engineering date 2025-06-01, supported revision/version
rules only, in-memory what-if proposals, synchronous provider calls, no real OEM/CAD/vehicle connection,
no automatic safety/compatibility conclusions from exposure, no automatic engineering approval and no
production availability/backup certification. Framework cookie Secure/HSTS and upstream logging acceptance,
tenant/resource isolation, live-model accuracy and operational capacity remain documented release gates.
