# AutoPLM Twin

## Project overview, architecture, setup and usage

Source reference: c191032. Documentation prepared on 2026-11-14. All examples are fictional synthetic
engineering data. This guide explains an implemented prototype, not certified vehicle engineering software.

## 1. What the project does

A PLM migration can satisfy a database schema while assigning the wrong hardware revision, software release
or vehicle variant. AutoPLM Twin captures original records, maps supported legacy schemas, independently
reconciles the result, verifies engineering relationships and compares original/target digital twins before
an authenticated person can publish a baseline.

The same records support dependency impact analysis, isolated what-if proposals, illustrative 2D vehicle
visualization, bounded agentic investigations and persistent human review. AI recommendation acceptance is
not engineering change approval. Public visitors receive only curated read-only synthetic snapshots.

Implemented capabilities include:

- Seeded A/B legacy data, mapping profiles, structured mapping plans and allowlisted field transformations.
- Hardware/software/variant/platform/BOM/change checks, mechanical parts/assemblies and source reconciliation.
- Selected-variant twins, canonical SHA-256 fingerprints, exact differences and fictional SimPy scenarios.
- Typed NetworkX MultiDiGraph relationships, provenance and deterministic reverse dependency paths.
- Digest-bound, in-memory original/proposed assessment without altering the approved baseline.
- LangGraph investigations with deterministic tools, evidence IDs, uncertainties and validated citations.
- Durable investigation reports, authenticated ACCEPT/REJECT decisions, history and separate promotion gates.
- Streamlit engineering workspaces and Auth0-backed reviewer login with independent FastAPI verification.

## 2. Architecture at a glance

```text
Public visitor -> Streamlit public workspace -> packaged synthetic JSON
Public visitor -> FastAPI public sample routes -> the same packaged snapshots

Reviewer -> Streamlit/Auth0 login -> API-audience access token
        -> FastAPI JWT + fresh reviewer grant + quotas/locks
        -> Migration / investigation / review services
        -> Deterministic models, engineering rules, twins, dependency graph
        -> MongoDB source, staging, approved manifests, reports and audit history

Trusted operator -> separate provisioning identity -> security metadata and grants
```

FastAPI and Streamlit run as separate processes. MongoDB is the only application database. Public browsing
does not need the API or MongoDB. Optional live LLMs propose structured plans/reasoning, while deterministic
tools and validation enforce the evidence contract. No LLM executes arbitrary code or approves changes.

| Technology | Actual purpose |
|---|---|
| Python / Pydantic | Application and typed engineering/request/evidence contracts |
| FastAPI / Uvicorn | HTTP service, dependency-based authorization and process serving |
| Streamlit / SVG / Plotly | Engineering console, record-linked 2D schematic and charts |
| MongoDB / PyMongo | Jobs, immutable-source provenance, publication manifests, reports and shared controls |
| NetworkX | Typed dependency graph and traversal; topology checks |
| LangGraph / LangChain | Bounded mapping/investigation orchestration and optional structured provider calls |
| SimPy | Fictional signal/state/timing simulation, not vehicle physics |
| Auth0 / Authlib / PyJWT | Hosted OIDC login, token acquisition and independent access-token verification |
| Pytest / Ruff / Mypy | Regression, lint and type checks |

The detailed [module architecture](ARCHITECTURE.md) lists every application, dashboard and script module,
with diagrams, interfaces, storage groups and data-flow boundaries.

## 3. Local setup

Use Python 3.13, Git and Docker Desktop (or a local MongoDB). The project declares Python >=3.11, but the
runtime selector and current CI use 3.13. Run commands at the repository root. Do not start duplicate API
servers; this project uses local 8010/8510 to avoid unrelated services already using 8000/8501.

### Install the locked project

```powershell
git clone https://github.com/sravasti12/AutoPLM-Twin.git
cd AutoPLM-Twin
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pip check
```

requirements.txt installs requirements-lock.txt and the editable project, including app/dashboard packages
and their packaged JSON, CSS and vehicle HTML. Do not add sys.path workarounds or regenerate the lock merely
to launch the project.

### Start MongoDB and FastAPI

```powershell
docker compose up -d mongo
$env:AUTOPLM_ENVIRONMENT = 'local'
$env:MONGODB_URI = 'mongodb://127.0.0.1:27017'
$env:MONGODB_DATABASE = 'autoplm_twin'
python -m uvicorn app.api:app --host 127.0.0.1 --port 8010
```

Keep this terminal open. Local Compose uses loopback access and a development database, not production
Atlas security. The application does not automatically load .env files. Set variables explicitly; never paste
production secrets into commands, screenshots, Git or chat. API documentation is at http://127.0.0.1:8010/docs.

### Start Streamlit in a second activated terminal

```powershell
.\.venv\Scripts\Activate.ps1
$env:AUTOPLM_ENVIRONMENT = 'local'
$env:AUTOPLM_API_URL = 'http://127.0.0.1:8010'
python -m streamlit run dashboard/streamlit_app.py --server.address 127.0.0.1 --server.port 8510
```

Open http://127.0.0.1:8510. Public Demonstration works immediately without a reviewer credential. Protected
workspaces require an authorized reviewer. The API URL uses Streamlit secrets first, environment second,
then http://localhost:8000; a stale secrets value can override a local environment value.

### Reviewer configuration

Local-only credentials use AUTOPLM_REVIEW_CREDENTIALS: a protected JSON map of lowercase SHA-256 digests
of high-entropy bearer secrets to backend-assigned subject/roles. The role is engineering_reviewer; the UI
accepts the original secret, never the digest. Provision it in a protected local environment as described in
the cloud/security runbook. Do not use this development registry on a hosted service.

Hosted mode uses the full .streamlit/secrets.example.toml structure: production environment, Render HTTPS
origin, exact HTTPS callback, random cookie secret >=32 characters, access-only exposure, confidential Auth0
client, issuer discovery URL, custom API audience, autoplm:access scope and PKCE S256. The backend separately
validates RS256/issuer/audience/azp/expiry/scope and current issuer/subject grants. New accounts receive no
engineering permission. Use the existing operator CLI with separate protected credentials for grants.

## 4. Guided usage

### Public demonstration

1. Open the public page and choose Equivalent synthetic migration or Hardware revision drift.
2. Inspect Migration summary and Digital twin comparison. These are recorded snapshots, not live jobs.
3. Expand Investigation evidence and inspect finding IDs, evidence classifications and missing conditions.
4. Inspect Provenance and the canonical artifact hash. No public control can mutate or approve records.

The hosted public URL is https://autoplm-twin.streamlit.app/. The latest measured browser checkpoint showed
public browsing working but reviewer login unconfigured. Configuration changes after that checkpoint require
fresh acceptance; this PDF does not claim a new hosted login test.

### Migration and digital twin validation

1. Authenticate as an authorized reviewer; enter Migration Workspace.
2. Generate/import a supported synthetic source envelope and use the offline mapper for a reproducible demo.
3. Inspect mapping status, validation findings and source/target differences. Resolve a mapping/repair review
   only through its explicit human workflow; deterministic validation runs again afterward.
4. Use ECU Compatibility Explorer and Digital Twin Explorer to inspect revisions, software, variants and
   exact difference paths. A graph path is potential exposure, not proof of incompatibility.
5. Promote only a verified, unchanged job with explicit approval. The backend independently revalidates
   before publication, using the authenticated subject for audit identity.

### What-if and vehicle exploration

Select a job/variant in Interactive 2D Vehicle, select an actual mapped component, and inspect revision,
applicability and assembly relationships. Import an existing typed EngineeringProposal JSON to assess a
copied candidate. Compare Original/Proposed, direct changes, potentially affected components and evidence
paths. Unknown/unassessed regions remain labeled. Proposals are in memory, digest-bound and not publishable;
reset/discard does not edit the baseline. Physical fit/strength and real vehicle safety are not assessed.

### Investigations and human review

1. In Investigation Workspace, choose a source-consistent approved baseline and vehicle variant.
2. Submit a focused request, for example: Inspect F0000-brake and explain its dependency exposure.
3. Use offline mode first. Inspect deterministic findings separately from potential exposure and any optional
   LLM reasoning. Check evidence IDs, provenance, baseline fingerprints, missing evidence and uncertainties.
4. Retrieve the persistent report or pending review queue. Enter mandatory comments and explicitly confirm
   ACCEPT or REJECT. Use separate reports to demonstrate both decisions.
5. Inspect persistent decision history. Duplicate/conflicting decisions are rejected; accepting a recommendation
   does not authorize migration promotion, proposal application or engineering publication.

### CLI examples without live providers

```powershell
autoplm generate --fleets 1 --seed 42 --source A --output artifacts/guide-demo.json
autoplm simulate --scenario valid --output artifacts/guide-simulation.json
autoplm benchmark --fleets 1 --seed 42 --mapper offline --output artifacts/guide-benchmark.json
```

Generation also writes separate canonical/mapping truth under data/ground_truth. CLI migrate/recover are
trusted-host database operations, not a replacement for hosted API authentication. Do not run recovery on
an active worker or point development commands at production. scripts/build_evidence.py rewrites evidence
and the dependency lock; it is not part of normal setup.

## 5. Testing and troubleshooting

```powershell
python -m pytest tests/unit -q
$env:AUTOPLM_TEST_MONGODB_URI = 'mongodb://127.0.0.1:27017'
python -m pytest tests/integration -q
python -m ruff check app dashboard tests scripts
python -m mypy --explicit-package-bases app dashboard scripts
python -m pip check
git diff --check
```

Integration tests use randomly named disposable test databases; never substitute a production URI. The live
LLM smoke test is explicitly opt-in, requires a model/key and incurs provider activity. It is not enabled by
this guide. The prior release recorded 735 passes including 12 real local MongoDB cases, one live-provider
skip, and green CI/Ruff/Mypy (39 modules)/pip checks. These results were not rerun merely to generate a PDF.

| Symptom | Check |
|---|---|
| ImportError for dashboard | Install requirements.txt from repository root; keep the editable project and packaged assets. |
| 401 / 403 | 401: invalid/missing/expired API token. 403: authenticated account lacks current reviewer authorization. |
| Reviewer login unconfigured | Apply the full protected Streamlit/Auth0 settings; do not substitute ID tokens or local credentials. |
| Startup blocked | Read the safe startup_failed stage/exception-class log; keep the fail-closed interlock intact. |
| 429 / timeout | Respect Retry-After, check saved reports before resubmitting and inspect shared locks with an operator. |
| Digest/twin mismatch | Inspect authoritative source, staging and selected variant; do not override validation to promote. |
| Wrong local service | Verify 8010/8510 and stop only positively identified AutoPLM instances. |

## 6. Deployment and limits

Target hosting is Streamlit Community Cloud, native FastAPI on Render, authenticated MongoDB Atlas and
Auth0. render.yaml starts one worker on PORT, checks /health, disables LLMs and automatic backend deploys.
Production startup requires validated OIDC, secure MongoDB and initialized shared controls. Backend client
secrets/cookie secrets are not needed; operator credentials never belong in runtime or Streamlit.

Use docs/CLOUD_DEPLOYMENT_RUNBOOK.md for exact env/TOML keys, Atlas roles/indexes, operator provisioning,
network allowlists, backup/restore and deployment order. Use docs/DEMONSTRATION_STATUS.md for measured
hosted status. Actual provider callbacks, cookie transport/HSTS, upstream log redaction, load/cold starts and
backup restoration remain release gates. Installed Streamlit signs cookies but omits Secure; this needs an
approved hosting/platform acceptance. Live-model behavior is not certified by offline synthetic tests.

The project is suitable for a clearly labeled synthetic portfolio demonstration. It is not production vehicle
approval software, an OEM PLM integration, a physical simulator or an autonomous engineering authority.
