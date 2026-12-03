# AutoPLM Twin: project learning guide

Learning baseline: source `c191032`, inspected 2026-11-29. This is the entry point for learning the actual
project. Phase 0 and the learning baseline are preserved in the log. **Phase 1 of the 3D mission was
approved, implemented and locally browser-verified on 2026-11-29**. Phase 2 read-only source/target
comparison is also implemented and locally tested; hosted acceptance remains unverified.

## How to use this documentation system

Read one section, follow the named source files, and then explain it in your own words before reading the
answer again. Use small copied synthetic examples, not production data. You do not need to memorize the
entire repository. Learn a request's journey and the reason for each boundary first.

| Document | When to read it |
|---|---|
| [Architecture deep dive](ARCHITECTURE_DEEP_DIVE.md) | Follow a component, interface, failure or data flow into source/tests. |
| [Development log](DEVELOPMENT_LOG.md) | Understand what actually changed in a phase and what was really tested. |
| [Technical decisions](TECHNICAL_DECISIONS.md) | Explain why a design fits this project and where it has costs. |
| [Interview preparation](INTERVIEW_PREPARATION.md) | Practice explanations, debugging, exercises and phase learning summaries. |

Status vocabulary throughout these files:

- **Implemented:** present in the inspected source; this alone does not prove runtime success.
- **Mock-tested:** tests substitute services, credentials, providers, HTTP or MongoDB with controlled doubles.
- **Locally verified:** the named local command/result was actually executed at the recorded checkpoint.
- **Historical verification:** a real earlier result, not a test rerun now.
- **Planned:** proposed work; class/file names may not exist yet.
- **Externally blocked/unverified:** needs provider/account/browser/hosting acceptance not established here.

This is AI-assisted development. Codex has generated and modified code and documentation. These notes do
not claim you independently wrote it, completed the exercises or already understand every module. In an
interview, distinguish what you have personally studied, tested and changed from what the assistant produced.

## 1. The business problem, before the technology

**PLM** means Product Lifecycle Management: organizing product definitions and changes over their life.
An automotive product definition can connect a vehicle variant to hardware, installed software, assemblies,
BOMs and approved engineering changes. An ECU is an electronic control unit. A BOM is a bill of materials:
which items an assembly contains, with quantities and revisions.

**Migration** means translating records from one schema/system to another. Renaming a field is easy;
preserving its meaning is harder. A source mass may be in grams, software versions are not decimal numbers,
and a record ID may be referenced by several other records. Losing a relationship can make individually
valid records describe an invalid vehicle configuration.

AutoPLM Twin demonstrates that distinction using fictional A/B legacy schemas. It preserves the source,
maps and stages records, independently checks the result, builds comparable configuration twins and requires
explicit authorized publication. It has no Teamcenter, Windchill, real OEM, CAN hardware or CAD integration.

Start with `app/data.py`, `app/models.py` and `tests/unit/test_synthetic_data.py`.

## 2. Python objects, schemas and validation

A Python dictionary stores named values. A **schema** says which values are required and what shapes they
may have. Pydantic models validate dictionaries into typed objects; they do not prove the underlying
engineering is sound. A software record can pass its schema while being incompatible with an ECU.

`Dataset` holds a discriminated union of supported entity models. The `kind` field selects the model.
`Finding` represents a failed or unknown engineering check. Learn dictionaries, lists, functions, classes,
type hints and exceptions before tracing the larger workflows.

Read `app/models.py`; compare its checks with `app/verification.py` rather than treating them as duplicates.

## 3. What a digital twin means here

A digital twin in this project is a structured **configuration representation** for a chosen vehicle variant:
installed ECUs and software, platform, relevant changes/BOMs and supported mechanical structure. It is not
an accurate physical vehicle model, live telemetry feed or safety certification.

`build_twin(records, variant_id)` constructs that representation. A SHA-256 **fingerprint** summarizes the
canonical serialized content. `compare_twins` examines content and reports precise paths, before/after
values and added/removed ECU nodes. A hash mismatch is evidence of changed content, not its explanation.

Read `app/twin.py` and `tests/unit/test_engineering.py`. Notice that selected ECU ordering is canonicalized;
not every list in every entity is automatically reordered.

## 4. How migration works in the backend

The **backend** is the Python code that validates requests, coordinates domain operations and stores results.
It is not just the web server. The service layer can also be used by a trusted local CLI.

1. `Upload` accepts a supported source envelope. `MigrationService.migrate` computes an idempotent job
   identity so replay can reuse the relevant persisted work rather than blindly creating duplicates.
2. Original rows and provenance are retained in `source_records`.
3. `mapping_graph` profiles records, proposes a plan and validates it. Unsupported mapping semantics can
   require human review. Transformations are allowlisted data operations, never generated executable code.
4. Validated canonical records enter `staging_records`, which are not approved publication.
5. `normalize_source` independently creates expected records. The service reconciles them, runs engineering
   verification and compares twins. Findings or differences prevent a passing migration.
6. Promotion requires explicit authorization and fresh validation. It verifies copies and commits an approved
   publication manifest; a cached verified status alone is insufficient.

Read `app/mapping.py`, `app/agents.py`, `app/source_adapters.py`, then `app/service.py`.

## 5. FastAPI: exposing functionality without losing control

**HTTP** is the request/response protocol between the dashboard and API. A route pairs a method and URL
with a Python function. FastAPI validates request models and uses **dependencies** to run authentication,
authorization and execution controls before an operation.

`app/api.py` creates the FastAPI application. Public sample/health routes are separate from engineering
routes. Protected handlers delegate to services and obtain identity from the authenticated principal.
HTTP 401 means authentication failed/missing; 403 means the identity lacks permission; 409 often indicates
an integrity/state conflict; 429 means a shared budget or execution capacity is exhausted.

Read a route, its dependencies and the service it calls. Reading only the route's final line misses security.

## 6. MongoDB: persistence, not just a place to put JSON

A **document** is a stored record; a **collection** groups documents. An **index** supports lookups or
constraints such as unique `(job_id, id)`. An **upsert** updates a match or inserts when none exists, so it
needs both update and insert permissions.

MongoDB stores source/staging/jobs/twins, entity publications, reports/decisions/audits and shared security
metadata. `Repository` supplies access patterns, indexes and integrity-aware readers. Service code also
performs explicit writes through the repository's database handle; it is not a completely abstract storage API.

A publication **manifest** records an approved count/digest on the job. Approved readers require that
manifest and verify its content. Partially copied entity documents are not an approved baseline.

Shared grants, quotas and locks are persistent so controls are not lost when Python restarts. Runtime and
operator identities have separate collection-level roles. Neither should receive blanket database readWrite.
Read `app/repository.py`, `app/security_store.py` and `config/atlas/`.

## 7. Frontend-to-Python communication: two different paths

The **frontend** is what the engineer interacts with. Streamlit executes Python to build the page and reruns
that script after widget interactions. Browser state and Python session state are related but not identical.

- Most engineering workspaces: Streamlit Python sends HTTP requests to FastAPI using httpx, with a bearer
  access token. FastAPI performs independent authorization; hiding a widget is not a security boundary.
- Existing vehicle visualization: Python creates SVG and passes it to a Streamlit custom-component iframe.
  JavaScript renders the SVG and sends a selected record identifier back through Streamlit messages. Python
  validates/uses that selection to refresh the inspector. The iframe does not need a database credential.
- Public demonstration: Streamlit reads packaged, allowlisted synthetic snapshots directly. It does not
  look up private MongoDB records or require an API key.

Read `dashboard/streamlit_app.py`, `dashboard/vehicle_workspace.py`,
`dashboard/vehicle_component/index.html` and `dashboard/public_workspace.py`.

## 8. Engineering rules and dependency graphs

**Deterministic** means the same supported inputs and parameters produce the same result. The verifier
checks rules such as unique identities, valid references, hardware/software allowlists, supported revisions,
interfaces, release status, variant context and BOM structure. Its default engineering as-of date is fixed for
reproducibility, not automatically today's real-world effectivity.

A **directed graph** stores entities and directional relationships. A **MultiDiGraph** keeps more than one
relationship between the same pair. AutoPLM edges point dependent -> dependency; reverse traversal asks
which dependents might be exposed to a changed item. Each path retains provenance and variant context.

Connectivity means a relationship exists. It does not prove compatibility. Dangling, ambiguous, cyclic,
unsupported and truncated relationships must be reported instead of being filled with guesses.

Read `app/verification.py`, `app/mechanical.py`, `app/impact_models.py` and `app/dependencies.py`.

## 9. What-if assessment and simulation are different operations

A **what-if** changes a copied configuration to ask what would differ. `EngineeringProposal` binds typed
add/replace/remove operations to a baseline digest. `assess` checks that digest, builds an isolated candidate,
then reuses verification, twins and graph traversal for original/proposed reports. `discard` returns a
discarded copy. This is in-memory assessment, not persistent engineering-change publication.

A **discrete-event simulation** models events advancing through time. SimPy produces fictional component
states/signals for the speed sensor, gateway, brake and cluster. It is not physical braking simulation. Current
events record time/component/state/signal, not measured per-edge packet routes or transport latency.

Read `app/what_if.py`, `app/twin.py` and their tests. A compatible version change can pass modeled rules
while still failing migration reconciliation if it differs from the captured expected source.

## 10. LangGraph, tools and AI recommendations

An **LLM** generates text/structured suggestions; it can be wrong. A **workflow graph** names steps and
controls which step follows. LangGraph coordinates bounded steps; it does not create engineering truth.

The mapping workflow proposes a MappingPlan, validates it and retries/requires review. The investigation
workflow extracts intent, plans useful tool calls, executes deterministic engineering tools, records evidence
and optionally synthesizes citation-grounded reasoning. Calls/attempts are bounded; repeated definitive
missing lookups are suppressed. Invented citations and unsupported reasoning are rejected.

Offline providers are deterministic implementations. Mocked provider tests simulate responses. Neither is
proof of actual live-model behavior. Live-provider verification and API credentials remain a separate gate.

Read `app/agents.py`, `app/investigation.py`, `app/investigation_service.py` and the LLM/reliability tests.

## 11. Authentication, authorization and human decisions

**Authentication** verifies who the caller is. **Authorization** decides what that identity may do.
Hosted Streamlit uses Auth0 OIDC authorization-code login and PKCE; it forwards an API-audience access
token, not an ID token. FastAPI independently validates signature, issuer, audience, expiry, permitted client
and scope, then reads the current issuer/subject reviewer grant. Email/profile roles do not grant access.

`InvestigationReviews` persists reports and conditional terminal ACCEPT/REJECT decisions with mandatory
comments and authenticated identity. A conditional update prevents two reviewers from silently overwriting
one another. Embedded decision history is canonical; central audit mirroring can fail and is disclosed.
Accepting an AI recommendation permits further consideration, not proposal application or job promotion.

Read `app/oidc_auth.py`, `app/review_auth.py`, `app/investigation_review.py` and provisioning/security tests.

## 12. The 3D renderer: implemented locally, hosted acceptance pending

A browser **renderer** converts positions, colors and geometry into pixels. **WebGL** is the browser's
graphics interface. **Three.js** supplies scenes, cameras, materials and meshes; **OrbitControls** moves
the camera. A **raycast** projects a pointer into the scene to find an actual selectable record marker.
These concepts describe presentation, not engineering verification or vehicle physics.

Read `app/demo_scenarios.py` first: it loads only packaged synthetic records, checks typed models and
hashes, and returns a detached copy. Then `dashboard/vehicle_scene.py` calls the existing `vehicle_view`,
verification and dependency builders. Its typed `VehicleScene` contains real IDs, findings, relationships,
variant context, unchanged twin fingerprint and an SVG fallback. No private database is queried.

`dashboard/vehicle_3d_workspace.py` passes JSON into the Streamlit iframe. `vehicle_bridge.js` accepts
parent render messages and returns allowlisted selected IDs. `vehicle3d.js` builds low-poly geometry,
camera controls and raycasting. Python validates the returned ID, updates session state and reruns the
inspector. The renderer reuses its scene/camera during ordinary selection reruns.

Body/wheels/chassis are decorative and unselectable. Hardware boxes, software spheres and context
octahedra correspond to actual records. Colors come from Python findings; missing/unassessed data is
explicit. Green is not engineering approval. Current public samples have no typed mechanical parts, so
that layer reports an honest empty state. Explosion offsets are illustrative, not physical motion.

The local MIT-licensed Three.js 0.181.2 modules are pinned with hashes and installed as package data.
Initial WebGL/asset failure restores selectable SVG. Local Windows Edge tests exercised actual rendering,
camera gestures, raycasting, touch emulation and fallback; installed-package Streamlit also passed.
No real mobile device, Safari/Firefox, hosted new 3D deployment, live model or current MongoDB run is claimed.
Phases 2–4 now add comparison, bounded what-if editing and recorded behavioral playback.
Live-provider verification and broader hosted/device acceptance remain separate later gates.

## 13. Deployment: source code versus running services

Packaging installs app/dashboard and their assets. Locally Uvicorn serves FastAPI and Streamlit serves the
dashboard separately. Hosted targets are Render, Streamlit Community Cloud, MongoDB Atlas and Auth0.
Setting source code correctly does not prove an already running worker loaded it.

Production startup validates OIDC/JWKS, secure MongoDB and initialized shared controls and fails closed
with sanitized stage logging. Public UI snapshots remain independent of private services. Hosted login,
current deployed revision, cookie/HSTS behavior and backup/restore need actual account/browser acceptance.
Use [cloud runbook](../CLOUD_DEPLOYMENT_RUNBOOK.md) for configuration; never learn by editing live data.

## 14. Initial study roadmap and future handover

This is a starting roadmap, not a claim that the final project handover has happened.

| Step | Learn first | Read / practice | Ready when you can explain |
|---|---|---|---|
| 1 | Python dictionaries, functions, classes, exceptions and types | models.py, data.py | Schema validity versus engineering validity. |
| 2 | HTTP, JSON and dependency injection | api.py, dashboard HTTP adapters | One request, its validation, authorization and response. |
| 3 | Persistence, unique indexes and conditional updates | repository.py, service.py | Source, staging, manifest and promotion revalidation. |
| 4 | Graph direction, traversal and canonicalization | dependencies.py, twin.py | Exposure versus compatibility; fingerprints versus differences. |
| 5 | Copies, provenance and reproducibility | what_if.py, mechanical.py | Why a hypothetical change cannot modify the baseline. |
| 6 | State machines, tools, evidence and LLM failure | agents.py, investigation.py | Deterministic decisions versus optional generated recommendations. |
| 7 | OIDC, tokens, grants, quotas and sessions | auth/security modules | Authentication, authorization and approval as separate gates. |
| 8 | Streamlit reruns and browser messages | vehicle_scene, vehicle_3d_workspace and component JS | Trace JSON into a mesh and selected ID back into the inspector. |
| 9 | Deployment, test evidence and debugging | CI, runbook and development log | What each test/environment proves and does not prove. |

At project closure, extend this into a final source/version-specific handover with actual 3D, live-provider,
hosted workflow and release evidence—or explicitly incomplete gates. Check off learning outcomes yourself;
passing automated tests does not establish that you can independently explain the code.

## Maintenance contract

After each approved phase update all five learning files plus README.md and PROJECT_PROGRESS.md.
Append a development entry; add/update decisions with status; revise actual diagrams; add source-grounded
questions and a ten-part learning summary. Preserve earlier evidence and date any corrections. The checklist
and append templates are in DEVELOPMENT_LOG.md. Repository-wide AGENTS.md makes this expectation
visible to future development sessions. Phase 1 approval was subsequently received; later phases still require their own approval.


### Phase 1 study order (2026-11-29)

Learn Python dictionaries/Pydantic -> deterministic hashes -> Streamlit reruns/session state -> browser
iframe messages -> Three.js scene/camera/mesh -> raycasting -> WebGL/package/browser tests. Read the
ten-part Phase 1 summary and five safe exercises in INTERVIEW_PREPARATION.md. This is AI-assisted
implementation; explanations/exercises are opportunities to learn, not claims you independently wrote it.


## Phase 2: understanding source/target comparison (2026-11-29)

A **difference** is a change in recorded configuration; a **finding** is a rule result; **potential exposure**
is a dependency path that calls for investigation. A compatible software version change can still be a
real source/target difference. None of these terms grants migration approval.

Read `load_vehicle_pair` in app/demo_scenarios.py, then `build_vehicle_comparison` in
dashboard/vehicle_comparison.py. The loader proves both packaged sides match the selected sample's
record provenance. The adapter validates detached records and uses the existing pure `assess` engine
for change/impact context, without persisting or applying its internal proposal. Actual `build_twin` and
`compare_twins` results determine scene fingerprints, difference paths and values.

`ComponentComparison` connects the relevant paths/findings to a record. `present_source`/`present_target`
mean variant membership, not whether a record exists anywhere in the dataset. Removed members remain
selectable ghosts. Change outlines and verification fill are separate so modified does not mean failed,
and potentially affected does not mean incompatible.

The Streamlit wrapper passes one or two scene payloads through the existing custom component. Two
scoped `createVehicleRenderer` instances share camera position/target only when linked. This is local
JavaScript presentation state; it makes no API call. Python independently validates selected IDs and
renders source/target records, exact differences, findings and paths. Small screens stack both views.

Study order: Python copies and Pydantic -> existing compare_twins paths -> pure assess/provenance ->
variant membership -> Streamlit state -> scoped DOM controls -> camera synchronization -> browser tests.
Public examples remain equivalent/revision-drift only; mechanical coverage uses the existing test fixture.
Read the Phase 2 ten-part interview/learning summary before attempting the exercises.


### Phase 2 final local evidence

Seven browser cases passed in source and installed environments; actual installed Streamlit selection
and paired-view switching also passed. Source/Target base views hide absent-member ghosts/change
outlines; overlay/paired modes show the Python-derived changes. See the final dated development-log
addendum for measured results, helper failures and verification limits. Hosted acceptance remains separate.


## Phase 3: isolated public experiments, not engineering authorization (2026-11-30)

**Implemented and locally tested.** A what-if experiment changes a **copy** of known synthetic data,
not the original approved dataset. `app/scenario_explorer.py` defines eight typed, versioned scenarios,
strict allowlisted controls and a `ScenarioResult`. It loads a hashed fixture bundle, copies the selected
baseline, builds actual `RecordChange`/`EngineeringProposal` input and reuses existing `assess`.

A **baseline digest** detects stale input. **Findings** describe rule failures/unknowns. **Twin differences**
describe configuration changes. **Impact paths** describe potential exposure, not incompatibility. The
record-check **migration preview** cannot authorize a real job: source-row reconciliation, staging locks,
authentication and publication remain outside this public calculator.

The compatible expected-update scenario illustrates a subtle distinction: it keeps the original baseline
unchanged but explicitly treats the candidate as a hypothetical updated expected release. That is why its
preview passes; actual target-only changes against an unchanged source still fail. See the regression.

The mechanical baseline is the existing test fixture, packaged separately for production imports—never
imported from tests at runtime. The runtime scenario uses an existing **recorded** SimPy trace. Live
deterministic Python recomputes configuration checks; the recorded behavior is replayed evidence only.
Configuration checks may pass while that trace demonstrates failure. No provider/model is invoked.

`dashboard/scenario_workspace.py` owns controls, pending edits, reset, stale-session checking and evidence
labels. It overlays final recorded states only on explicitly matched hardware functions. The existing 3D
wrapper/adapter supplies actual record geometry and inspection. Reset replaces the session's disposable
result with its original baseline; it never deletes historical records or changes authorization.

Study order: copy versus mutation -> Pydantic/allowlists -> digest/reference policy -> assess/verify/compare
-> Streamlit callbacks/session state -> configuration versus recorded runtime -> tests and explicit limits.
Phase 1/2 statements about no scenario editing describe their earlier checkpoints; this Phase 3 section
supersedes that limitation only for these bounded synthetic controls. Animation/live AI remain later work.


### Phase 3 final evidence and trace scope — 2026-12-01

Latest focused suite: 34 passed after adding the explicit F0000-standard trace association/refusal
regression. Source and installed WebGL suites each passed the same 15 cases. Actual installed Streamlit
edit/assess/reset/runtime and touring-unassessed acceptance passed. Runtime association requires both
the exact recorded variant and an explicit matching hardware-function event; shared function names alone
are insufficient. See DEVELOPMENT_LOG for overlapping run counts, commands and external limits.


## Phase 4: learning recorded behavior replay (2026-12-01)

**Locally implemented and tested; not a real vehicle simulation.** An **event** says what the synthetic
model recorded at a time. A **frame** is the latest recorded state of each supported hardware record up
to that time. **Playback** moves a browser clock over those frames; it does not rerun the model, create
new engineering facts or change configuration verification.

Start with app/playback.py. The offline builder calls the existing simulate function for normal and fixed
sensor-failure cases. load_playback checks the manifest/baseline/variant and binds the four model functions
to actual hardware records. It precomputes frames, event IDs, source pointers and cautiously supported
signal evidence. The existing mechanical/what-if/public snapshots and fingerprints stay unchanged.

The frontend controller in vehicle_component/playback.js owns time, speed, play/pause/seek and history.
requestAnimationFrame schedules browser work while playing; it is not a vehicle clock or a model call.
The renderer paints the selected precomputed frame and declared-route highlights. Geometry itself remains
illustrative. Inspect sends only the existing allowlisted record ID to Python, while the same recording
keeps its local clock on ordinary reruns. Selecting a different recording resets/pauses replay.

Recorded FAILED/DEGRADED can coexist with passed configuration checks. No software event is inferred
from hardware failure. Function names alone cannot authorize cross-variant reuse: only F0000-standard is
recorded. The signal line is one possible declared network path, not proof of measured routing/latency.

Study order: dictionaries/lists -> event versus snapshot -> integrity hashes -> deterministic reductions ->
Streamlit/iframe state -> requestAnimationFrame/cancellation -> Three.js presentation -> layered tests.
The Phase 4 interview summary includes five safe exercises; they are proposals, not completed user work.


## Phase 5 partial checkpoint — 2026-12-01

An LLM proposes structured actions; Python validates and executes allowlisted tools. Evidence is the
retrieved fact plus its identifier/provenance, not model confidence. A response can be valid JSON yet fail
the application's typed contract. Without evidence, evidence-grounded synthesis cannot succeed.

Study `app/investigation.py` (extract/decide/summarize and deterministic tool boundaries), then
`app/agents.py` (mapping graph), `app/resolution.py` (constrained repair), then
`dashboard/engineering_assistant.py` (archived presentation). The new public panel only reads packaged
samples and links explicit findings to actual visible scene records; it does not ask an LLM or approve work.

Status: panel implemented and AppTest-tested; live local smoke failed; live mapping/repair/synthesis
acceptance remains unverified. Learn Python dictionaries -> Pydantic validation -> tool/evidence contracts
-> LangGraph stages -> Streamlit state -> human authorization. See the Phase 5 learning summary in
INTERVIEW_PREPARATION.md for exercises; none is claimed completed by the user.


## Understanding the Phase 5 planner correction

JSON is a format; Pydantic validates its meaning for this application. For example, `verify` checks
the whole dataset and cannot accept a component ID. A generated JSON schema describes fields but does
not automatically translate every Python cross-field validator. The reproduced local model response
violated that rule; the validator correctly stopped it. The prompt now explains the same contract.

LangGraph nodes pass dictionary updates: request -> extracted targets/needs -> proposed calls ->
validated deterministic tools -> evidence -> report -> checked citations. Planning sees earlier
evidence and attempts; it is not allowed to treat its own guesses as retrieved facts. Learn field
validation, cross-field validation and state updates before studying provider integration.
Human authorization lives outside this proposal/evidence flow. A valid report is not permission to
change engineering data. Actual live outcomes and remaining gaps are recorded in PROJECT_PROGRESS.md.



### Reproduce the bounded local Phase 5 checks

Use the existing virtual environment and an already installed/running local Ollama model. These tests
use generated synthetic records, not MongoDB or live hosted authentication. Do not enable the opt-in
flag in CI or point this example at a hosted service with the local placeholder credential.

```powershell
$env:AUTOPLM_LLM_PROVIDER = 'openai_compatible'
$env:AUTOPLM_LLM_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:AUTOPLM_LLM_MODEL = 'llama3:latest'
$env:OPENAI_API_KEY = 'ollama' # ignored local client placeholder, not a production credential
$env:AUTOPLM_LLM_STRUCTURED_METHOD = 'json_schema'
$env:AUTOPLM_LLM_TIMEOUT = '120'
$env:AUTOPLM_LLM_RETRIES = '0'
$env:AUTOPLM_LLM_MAX_TOKENS = '512'
$env:AUTOPLM_LLM_TOKEN_PARAMETER = 'max_tokens'
$env:AUTOPLM_RUN_LIVE_INVESTIGATION = '1'
.\.venv\Scripts\python.exe -m pytest tests/live -q --tb=short --basetemp=artifacts/phase5-manual -p no:cacheprovider
Remove-Item Env:AUTOPLM_RUN_LIVE_INVESTIGATION
```

This invokes actual inference and may fail; passing mocked tests is not a substitute. Do not repeat
failing inference without a specific correction. Individual structured outputs/timings are saved under
the selected basetemp. Never place real credentials in tracked files or paste them into documentation.
For a single synthetic planner diagnostic, use
`python scripts/diagnose_investigation_planner.py --run-live --output artifacts/planner-diagnostic.json`
after configuring the provider. It records only safe structure, error locations/types and timing.



### Phase 5 token-cap compatibility correction

A no-network inspection of the installed ChatOpenAI payload showed `max_completion_tokens=1024`.
Ollama **0.40.18**, the actual local version, declares only `max_tokens` in its chat request type.
This is a verified client/server parameter mismatch; it does not by itself prove every timeout had
that sole cause. See [the matching Ollama source](https://github.com/ollama/ollama/blob/v0.40.18/openai/openai.go)
and [the official compatibility reference](https://docs.ollama.com/api/openai-compatibility).

`app/llm_config.py` now accepts explicit `AUTOPLM_LLM_TOKEN_PARAMETER=max_tokens` only with
`AUTOPLM_LLM_PROVIDER=openai_compatible`. The SDK's `extra_body` supplies the identical validated
numeric cap after LangChain's rewrite. Other providers keep the default max_completion_tokens behavior.
Unknown parameters or legacy mode without an explicit compatible provider fail configuration validation.
This does not increase any cap. A MockTransport wire test checks the final serialized request, rather
than merely checking constructor arguments. **13 settings tests passed in 3.30s**.

For the local Ollama reproduction instructions above, also set:
```powershell
$env:AUTOPLM_LLM_TOKEN_PARAMETER = 'max_tokens'
$env:AUTOPLM_LLM_MAX_TOKENS = '512'
```
The final live run uses timeout120s, retries0 and cap512, except the explicit truncation-negative case,
which uses the minimum permitted cap128. Earlier runs without the corrected wire parameter remain
historical evidence, not proof of server-side token-cap enforcement.



### Optional manual next-model setup (planned, not executed)

The installed llama3:latest configuration has not met all acceptance gates. A smaller local candidate
for a separate Phase 5 trial is [qwen2.5:1.5b](https://ollama.com/library/qwen2.5:1.5b), whose published
model page lists a 986MB package and structured-JSON instruction capabilities. This is a candidate,
not a verified fix or engineering endorsement. No download, installation or inference with this model
was performed in this checkpoint. The mission requires manual setup before using an additional model.

If you choose that trial, run these commands manually in Windows PowerShell from the repository:
```powershell
ollama pull qwen2.5:1.5b
$env:AUTOPLM_LLM_PROVIDER = 'openai_compatible'
$env:AUTOPLM_LLM_BASE_URL = 'http://127.0.0.1:11434/v1'
$env:AUTOPLM_LLM_MODEL = 'qwen2.5:1.5b'
$env:OPENAI_API_KEY = 'ollama' # ignored local placeholder, not a hosted credential
$env:AUTOPLM_LLM_STRUCTURED_METHOD = 'json_schema'
$env:AUTOPLM_LLM_TOKEN_PARAMETER = 'max_tokens'
$env:AUTOPLM_LLM_TIMEOUT = '120'
$env:AUTOPLM_LLM_RETRIES = '0'
$env:AUTOPLM_LLM_MAX_TOKENS = '512'
$env:AUTOPLM_RUN_LIVE_INVESTIGATION = '1'
.\.venv\Scripts\python.exe -m pytest tests/live -q --tb=short --basetemp=artifacts/phase5-qwen-trial-1 -p no:cacheprovider
Remove-Item Env:AUTOPLM_RUN_LIVE_INVESTIGATION
```
Use a new artifact directory for each justified trial; retain previous failures. Success must be measured
with unchanged engineering/approval/citation checks. A different model is not permission to proceed to Phase 6.



### Phase 5 measured continuation outcome

Phase 5 remains **incomplete**. Final actual Ollama llama3:latest run: **4 passed, 3 failed in691.61s**.
Lookup/evidence/grounded synthesis, blocked design escalation, fail-closed transport and actual128-token
truncation rejection passed. Dataset verification planning returned no calls; mapping (two attempts)
and source restoration timed out. A typed plan can still fail its engineering objective. Escalation passed
the safety boundary, not recommendation quality: unsupported unnecessary actions remained blocked.

Full unit regression: **812 passed**; later focused regressions: **84 passed**; Ruff, scoped Mypy49 files
and dependency checks passed. Counts overlap and are not live/cloud acceptance. Exact sanitized outputs
and timings: [Phase 5 live evidence](evidence/phase5_live_acceptance.json). No new model was installed;
manual candidate setup remains unverified. No Phase 6, commit, push or deployment.



Final diagnostic closeout: added a mocked initialization-failure check so misconfigured provider errors
cannot dump their exception messages from the standalone diagnostic. Final focused run: **85 passed in
3.82s** (supersedes the 84-test checkpoint above); no new inference. Full unit result remains812 from
the earlier recorded run, not an invented combined total. The additional test-only cases and diagnostic
startup sanitization were covered by the focused run. Application/provider implementation was unchanged.


## Phase 5 finalization learning checkpoint — 2026-12-02

The saved 2026-12-01 baseline was checked against its JSON evidence: the last batch had four passes
and three failures. Those records are preserved. Current changes are contract clarifications, not
relaxed schemas: explicitly distinguish missing verification, successful verification with findings,
successful verification without findings, and unavailable verification. A component read never
substitutes for verification. The current live dataset-plan case requested verify with no entity_id
and executed the actual deterministic tool successfully.

Mapping now explains the MappingPlan output layout and concise source/unit evidence. Repair now
explains RepairPlan fields, differing-source-field restoration, and empty actions for a design choice.
These prompts retain all source inputs, transform restrictions and Pydantic checks. No timeout,
token cap, SDK retry limit or graph attempt limit was increased. No new model/provider/dependency.

The current core live path produced a complete report, valid grounded reasoning, immutable baseline
and zero independent deterministic findings. The verification was an explicit test-harness call to
verify(records); do not claim the lookup agent invoked verify. Actual model planning invoked component.
All real evidence, report fields and timings are retained by the live fixture, separately from mocked tests.

Important architecture distinction: investigation and mapping use LangGraph. Source restoration uses
a direct LLMRepairPlanner call followed by resolution.propose and the service's deterministic/human gates;
it is not a separate LangGraph workflow. A provider timeout before a response does not implicate MongoDB
retrieval or prove invalid JSON. Prompt character measurements are not token counts, and CPU observation
does not isolate prefill, generation and queue latency. Final capability outcomes are recorded at closeout.



### Phase 5 release disposition — 2026-12-02

Phase5 is finalized **LIMITED for portfolio demonstration**, under the user's bounded-finalization
criterion; this supersedes the earlier keep-tuning/full-acceptance gate, not the recorded history.
The whole AI system is not fully accepted. Core lookup/report/grounding and dataset verification passed
actual Ollama acceptance. Mapping remains UNSUPPORTED after two corrected120s attempts. Restoration
remains UNSUPPORTED after a timeout and a typed but semantically unsafe, blocked plan. No further tuning
or model/provider changes for this release.

The model's last restoration confused affected software/variant IDs with authoritative source records.
Pydantic accepted the shape, but the escalation flag blocked application; replay tests prove unsupported
actions also get rejected when that flag is counterfactually cleared. This is not live repair success.
The deterministic mapper and source-restoration modes remain explicit choices, not fabricated LLM fallback.

Main live batch:5 passed/2 failed in788.17s; final unchanged restoration retry:1 failed in101.81s.
Full unit suite:817 passed in149.60s with2469 existing mongomock deprecation warnings; focused136 passed
in8.38s; Ruff, Mypy49 files and dependency checks passed. These are distinct, overlapping verification
scopes, not a combined pass count or hosted/real-MongoDB acceptance.

See [closure evidence](evidence/phase5_closure_acceptance.json) for the complete actual report, evidence
path, model responses, prompt character counts, timings and validation results. Character counts are not
token counts; timed-out calls provide no response to validate. Exact server generation/queue contribution
was not measured. The independent core-baseline verify() check is labelled test-harness verification;
the lookup agent invoked component, while the separate dataset test invoked the actual verify tool.

All previous results remain historical. No secrets, raw provider headers or hidden reasoning are recorded.
No commit, push or deployment. Phase6 needs separate approval; the next action is review of the exact
24-file proposed milestone inventory in PROJECT_PROGRESS.md, not another model installation or tuning run.

### Phase 6: precise timestamp rejection diagnostics — 2026-12-04

The owner reports `invalid_timestamps` as the current hosted failure; the previous authorized-party
failure is not the subject of this checkpoint. The exact failing timestamp path is still unverified.
Protected logs now distinguish `expired_token`, `issued_at_in_future`, `not_before_in_future`,
`invalid_exp_type`, `invalid_iat_type`, `invalid_nbf_type` and `invalid_token_lifetime`.
Missing/null required timestamps retain `missing_required_claim`. An unfamiliar PyJWT future-time
exception retains the safe `invalid_timestamps` fallback instead of inventing a field attribution.

Signature verification, trusted keys, RS256, issuer/audience/azp/scope, integer requirements,
5-second leeway and `0 < exp - iat <= 3600` are unchanged. Pinned PyJWT2.15.1 errors are classified using
fixed internal message comparisons only; messages, tokens, identities, claims, values and traces are
never logged. The first failed gate wins: for example, an already-expired boolean exp may be classified
as expired by PyJWT before the application's strict type check. Generic HTTP401 remains unchanged.

Verification:230 relevant tests passed in34.67s,1675 existing mongomock UTC deprecation warnings.
This includes22 added frozen-clock/fallback cases and updated expectations for existing diagnostic
cases; no security test was removed. Ruff passed; scoped Mypy2 security modules passed;
git diff --check passed. No live provider/database or hosted authentication acceptance was performed.

After an approved Render deployment, sign out/sign in and retry the protected identity/workspace
request. Inspect only the resulting fixed reason code. Do not export tokens or timestamp values and
do not change configuration speculatively. Phase6 remains open until hosted reviewer access passes.

Learn: iat means issued-at, exp means expires-at, and optional nbf means not-before; all are epoch-second
timestamps. Leeway tolerates only the existing five seconds of boundary skew, while lifetime is the
difference between exp and iat. These are different checks. Never increase either bound just to make
login pass. Read OIDCValidator._validate and _rejection_reason before the frozen-clock tests.
