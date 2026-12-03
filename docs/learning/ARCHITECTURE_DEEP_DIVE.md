# Architecture deep dive: actual interfaces and data flow

Baseline: `c191032`, inspected 2026-11-29. See [complete module catalog](../ARCHITECTURE.md) for every
module; this document explains the major boundaries in a study-friendly form. Paths below are repository
relative. Named tests are evidence to read, not a claim they were rerun during this documentation setup.

## 1. Learn the layers before the files

A **contract** defines data shape. An **adapter** translates between shapes. A **service** coordinates a use
case. A **repository** supplies persistence operations. A **renderer** presents results. Confusing these
responsibilities makes it tempting to put compatibility logic into a UI or trust a model's suggestion.

```mermaid
flowchart LR
    Public[Public visitor] --> PUI[Streamlit public workspace]
    PUI --> Snapshots[Packaged synthetic snapshots]
    Reviewer[Reviewer] --> Login[Auth0 and Streamlit login]
    Login -->|Access token| API[FastAPI routes]
    API --> Auth[JWT plus fresh reviewer grant]
    Auth --> Controls[Quotas and locks]
    Controls --> Services[Migration and investigation services]
    Services --> Domain[Models, mapping, verification, twins and dependencies]
    Services --> DB[MongoDB records and reports]
    Auth --> Security[MongoDB grants and shared security]
    Controls --> Security
    Operator[Trusted operator CLI] --> Security
```

The diagram above preserves the original service/security overview. The subsequently implemented
Phase 1 public 3D branch is detailed below; browser/hosted evidence remains separate from Python tests.

## 2. Canonical contracts and source adapters

**Purpose:** turn supported raw records into explicit typed data and retain an independent expected result.

| Study field | Actual implementation |
|---|---|
| Paths | app/models.py, app/mapping.py, app/source_adapters.py, app/data.py |
| Interfaces | Dataset and entity models; MappingPlan/FieldMapping, profile, baseline, transform, validate_plan; normalize_source; generate |
| Inputs | Legacy entity dictionaries, schema A/B, mapping proposals, optional seeded synthetic inputs. |
| Outputs | Canonical records or validation errors; expected source interpretation; separate synthetic ground truth. |
| Dependencies | Pydantic, packaging.version, allowlisted transforms and explicit source contracts. |
| Communication | Migration graph proposes mappings; service uses mapping output and independently normalized source. |
| Errors | Extra/missing fields, unsupported units/types/transforms, nonfinite quantities and invalid versions are rejected. |
| Tests | test_synthetic_data.py, test_domain_mapping.py, test_mapping_workflow.py, test_source_adapters.py. |

The source adapter does not import the generator alias dictionary or mapper transformation registry.
Independent implementation helps detect a mapper bug rather than confirming the same bug twice. It still
shares canonical models/defaults; it is not an independent physical engineering oracle for arbitrary PLM data.

## 3. Migration service and publication

**Purpose:** coordinate a migration while preserving provenance and preventing invalid publication.

| Study field | Actual implementation |
|---|---|
| Paths | app/service.py, app/repository.py, app/agents.py, app/resolution.py |
| Interfaces | Upload, MigrationService.migrate/validate/promote/decide_mapping/propose_repair/decide_repair/report; Repository.source/records/approved_records/audit |
| Inputs | Supported source envelope, mapper mode/plan, job ID, explicit authenticated decisions. |
| Outputs | Persisted job state, source/staging, findings, twins, approved manifest, repairs and reports. |
| Dependencies | Mapping graph, independent source adapters, verify, twin construction/comparison and PyMongo. |
| Communication | API/CLI calls service; service invokes domain functions and repository/direct db operations. |
| Errors | Unsupported source, conflicting state, provenance drift, stale staging, lock loss and failed fresh validation block progress. Partial publication is not an approved manifest. |
| Tests | test_migration.py, test_additional_gates.py, test_persistence_api.py, test_promotion_authorization.py; integration/test_mongodb.py. |

```mermaid
sequenceDiagram
    participant UI as Reviewer UI
    participant API as FastAPI
    participant S as MigrationService
    participant V as Domain validation
    participant DB as MongoDB
    UI->>API: POST job with access token and source
    API->>API: Authenticate, authorize and enforce limits
    API->>S: migrate
    S->>DB: Retain source and stage typed records
    S->>V: Reconcile, verify and compare twins
    V-->>S: Findings and differences
    S->>DB: Persist validation state
    UI->>API: Explicit promote decision
    API->>S: promote(job, principal.subject)
    S->>V: Fresh validation plus staging digest check
    S->>DB: Conditional lock, copy, verify, audit, commit manifest
    S-->>UI: Approved job or rejected operation
```

An **idempotent** request can be replayed without blindly duplicating the intended work. A **compare-and-set**
write succeeds only if the stored state/revision still matches its precondition. This supports concurrency
gates without claiming a multi-document transaction around every migration operation.

## 4. Engineering verification and twins

**Purpose:** separate typed shape, engineering rules, content comparison and illustrative behavior.

| Study field | Actual implementation |
|---|---|
| Paths | app/verification.py, app/mechanical.py, app/twin.py |
| Interfaces | verify, verify_mechanical, build_mechanical_structure; build_twin, compare_twins, scenario_records, simulate |
| Inputs | Canonical records, selected variant, optional reference/as-of date/scenario/ticks/fault point. |
| Outputs | Finding objects; selected configuration snapshot/fingerprint; path-based before/after differences; recorded events/states. |
| Dependencies | NetworkX, SimPy, packaging.version and existing domain contracts. |
| Communication | Service, what-if and investigation tools reuse these functions; UI adapters consume results. |
| Errors | Unknown variants, invalid scenario/bounds or inconsistent records fail or emit explicit findings/unknown states; migration findings/differences prevent pass. |
| Tests | test_engineering.py, test_mechanical.py, test_additional_gates.py, test_migration.py. |

Canonicalization is deliberately scoped. Installed ECU ordering does not change a twin fingerprint; the
code does not promise every arbitrary record/list reorder is equivalent. compare_twins maps ECU identities
to precise paths rather than reporting only list positions. Read the hardware-revision regression to see
how the path connects a visible difference to an engineering record.

## 5. Typed dependency graph

**Purpose:** explain potential upstream exposure while retaining relationship meaning and uncertainty.

| Study field | Actual implementation |
|---|---|
| Paths | app/impact_models.py, app/dependencies.py |
| Interfaces | EngineeringNode, DependencyEdge, Provenance, RelationshipContext, GraphIssue, ImpactPath; build_dependency_graph, reverse_dependencies |
| Inputs | Actual supported entities and their explicit references/BOM relationships. |
| Outputs | EngineeringDependencyGraph with MultiDiGraph, resolved/unassessed issues and deterministic bounded traversal. |
| Dependencies | NetworkX, typed model registry and provenance contracts. |
| Communication | Mechanical builder, what-if engine, investigation tools and visual adapters reuse the same graph. |
| Errors | Duplicate/ambiguous/dangling/unsupported references remain diagnostic; bounded traversal reports truncation and handles cycles. |
| Tests | test_dependencies.py, test_mechanical.py, test_what_if.py, test_vehicle.py. |

Edges point **dependent -> dependency**. A variant can install hardware and configure software, while an
assembly contains a part. Those are different edges even if they share endpoints. Reverse traversal asks
who depends on the changed entity, carrying variant context so one variant's installation does not silently
contaminate another's impact report. Constraints/annotations do not all propagate structural impact.

## 6. Isolated what-if

**Purpose:** compare a proposal against a baseline without changing authoritative records.

| Study field | Actual implementation |
|---|---|
| Path | app/what_if.py |
| Interfaces | RecordChange, EngineeringProposal, Assessment, baseline_digest, assess, discard |
| Inputs | Baseline records and digest-bound whole-record add/replace/remove proposal, selected variants/bounds. |
| Outputs | assessed/stale/discarded result, copied candidate, direct changes, findings, twin comparisons and impact paths. |
| Dependencies | Dataset, canonical digest, verify, build_twin/compare_twins, typed graph/traversal. |
| Communication | UI/investigation tools invoke pure assessment; no proposal persistence or apply endpoint exists. |
| Errors | Stale digest, duplicate operations, invalid identities/kind replacement or malformed models block assessment. |
| Tests | test_what_if.py, test_vehicle.py, test_mechanical.py. |

The baseline is deep-copied; comparing both graphs preserves evidence for removals as well as additions.
A valid assessed candidate is not automatically a valid migration, nor permission to publish it.

## 7. Mapping and investigation graphs

**Purpose:** bound optional AI proposals with typed outputs and deterministic evidence.

| Study field | Actual implementation |
|---|---|
| Paths | app/agents.py, app/investigation.py, app/investigation_service.py, app/resolution.py, app/investigation_evaluation.py |
| Interfaces | mapping_graph, OfflineMapper/LLMMapper; InvestigationRequest/ToolCall/ToolEvidence/InvestigationReport, EngineeringTools, OfflineInvestigator/LLMInvestigator, investigate; InvestigationService.load/run; RepairPlan/propose |
| Inputs | Source records/profile or a request plus authoritative copied baseline; optional configured provider. |
| Outputs | Mapping state, bounded evidence-backed report, uncertainties/missing evidence or constrained repair suggestion. |
| Dependencies | LangGraph, optional LangChain ChatOpenAI, deterministic domain tools and citation validators. |
| Communication | InvestigationService verifies approved/source-equivalent baseline before graph invocation; report service may persist its result. |
| Errors | Provider/structured-response failures are sanitized; invalid/missing citations and unsupported reasoning are rejected. Definitive missing IDs suppress redundant lookups; transient errors are not automatically treated as absence. |
| Tests | test_investigation.py, test_investigation_llm.py, test_investigation_reliability.py, test_investigation_api.py, test_mapping_workflow.py; live/test_investigation_live.py is opt-in. |

Investigate the data, not hidden model reasoning. A report exposes tool history, provenance, deterministic
findings, supported conclusions and missing conditions. The live provider is an optional source of structured
suggestions; changing it cannot independently change the publication gate.

## 8. Persistent human review

| Study field | Actual implementation |
|---|---|
| Purpose/path | Preserve baseline-bound reports and auditable decisions: app/investigation_review.py. |
| Interfaces | StoredInvestigation, ReviewInput, ReviewDecision, ReviewHistory, ReviewQueue, InvestigationReviews.create/get/queue/history/decide. |
| Inputs | Authoritative request/result and authenticated principal; explicit ACCEPT/REJECT with comments. |
| Outputs | Persistent investigation_reports document, pending queue or terminal decision history; audit mirror status. |
| Dependencies | InvestigationService, report digest, PyMongo conditional writes and Repository.audit. |
| Communication | FastAPI exposes create/read/queue/history/decision routes; dashboard calls them and renders typed responses. |
| Errors | Corrupt report/baseline reference, missing identity/role/comments, duplicate/conflicting decision or storage failure is rejected/disclosed. |
| Tests | test_investigation_review.py, test_investigation_api.py, test_investigation_workspace.py; real MongoDB integration tests include persistence/concurrency. |

```mermaid
sequenceDiagram
    participant UI as Authenticated reviewer
    participant API as API and authorization
    participant B as Baseline service
    participant G as Investigation graph
    participant DB as MongoDB
    UI->>API: Create investigation report
    API->>B: Load approved, integrity-checked variant
    B->>G: Copied records and context
    G-->>API: Evidence, findings, uncertainties
    API->>DB: Store baseline-bound report
    UI->>API: Confirm ACCEPT/REJECT and comments
    API->>DB: Conditional pending-to-terminal update
    API->>DB: Mirror audit event
    API-->>UI: Decisions and mirror status
```

## 9. Identity, authorization and production startup

| Study field | Actual implementation |
|---|---|
| Paths | app/oidc_auth.py, app/review_auth.py, app/security_store.py, app/execution_security.py, app/startup_diagnostics.py, scripts/manage_reviewers.py. |
| Interfaces | OIDCConfig/OIDCValidator; ReviewPrincipal/authenticated_review_user/authorized_reviewer; SecurityStore; engineering_operation/engineering_decision/RequestSizeLimit; startup_stage. |
| Inputs | Bearer access token, protected configuration, issuer/subject grant and shared policy/budget metadata. |
| Outputs | Verified identity and current role, bounded execution/decision permit, or denied/unavailable response. |
| Dependencies | Auth0 discovery/JWKS, PyJWT, verified TLS MongoDB, majority writes, primary reads and existing role JSON. |
| Communication | API dependencies enforce roles/quotas/locks; Streamlit forwards token only. Operator CLI uses a separate provisioning credential, not a public endpoint. |
| Errors | 401 invalid/missing token; 403 insufficient role; 429 budget/capacity; 503 unavailable authorization. Startup errors log only stage/class and retain a generic fatal error. |
| Tests | test_oidc_auth.py, test_review_identity.py, test_security_boundaries.py, test_execution_media_types.py, test_promotion_authorization.py, test_atlas_roles.py, test_reviewer_provisioning.py, test_startup_diagnostics.py. |

RS256/issuer/audience/expiry/azp/scope checks cannot be replaced by UI identity hints. Runtime reads grants
and policy; it cannot grant itself reviewer access or overwrite policy. Startup does not initialize missing
production controls. Locks do not automatically expire while work might still run; recovery needs confirmed
stopped workers and exact-owner matching. Collection privileges are not field-level immutability guarantees.

## 10. Frontend, public snapshots and present vehicle component

| Study field | Actual implementation |
|---|---|
| Paths | dashboard/streamlit_app.py, reviewer_login.py, public_workspace.py, investigation_workspace.py, vehicle.py, vehicle_workspace.py, vehicle_component/index.html; app/public_samples.py. |
| Interfaces | configured_backend_url/validate_login_settings/reviewer_credential; api_request/validated/display_report; render_public_workspace; vehicle_view/vehicle_svg/render_vehicle. |
| Inputs | Packaged public sample, protected API response, selected record, imported digest-bound proposal or access token. |
| Outputs | Streamlit widgets/plots, SVG/inspector, report/history views and selection messages. |
| Dependencies | Streamlit/httpx; existing domain functions for copied vehicle assessments; HTML component protocol. |
| Communication | Python-to-API HTTP; Python-to-iframe SVG; iframe-to-Python selected ID. Public snapshot path avoids API/DB calls. |
| Errors | Sanitized HTTP/export/login messages, stale proposal rejection, unknown records and missing public artifact failures; no private database fallback. |
| Tests | test_dashboard.py, test_reviewer_login.py, test_investigation_workspace.py, test_vehicle.py, test_public_samples.py. |

```mermaid
sequenceDiagram
    participant User as Engineer
    participant UI as Streamlit Python
    participant Frame as Current SVG iframe
    User->>UI: Select variant or proposal
    UI->>UI: Build view using actual records/assessment
    UI->>Frame: SVG and current selection
    User->>Frame: Click or keyboard-select component
    Frame->>UI: Selected record ID message
    UI->>UI: Validate ID and update session state
    UI-->>User: Rerender inspector/highlight
```

## 11. Implemented public 3D branch — Phase 1, 2026-11-29

| Component | Actual interface, inputs/outputs and dependencies |
|---|---|
| `app/demo_scenarios.py` | `VehicleBaseline`/`VehicleBaselines` validate fixed synthetic data; `build_vehicle_baselines(Path)` reproduces two input artifacts; `load_vehicle_baseline(sample_id)` returns copied records only after existing sample, manifest and target-record provenance checks. Uses Dataset, generate, artifact_hash/load_sample and importlib.resources. |
| `app/public_data/vehicle_baseline_v1.json`, `vehicle_manifest_v1.json` | New explicit visual inputs and their canonical hash; no private DB fallback. Original public sample artifacts/hashes stay unchanged. |
| `dashboard/vehicle_scene.py` | `build_vehicle_scene(records, variant_id, synthetic=...) -> VehicleScene`; `SceneNode` holds real record, type, status/text, illustrative position, findings, applicability and configuration. Calls vehicle_view/vehicle_svg, verify and build_dependency_graph. Preserves twin fingerprint and actual edge provenance. |
| `dashboard/vehicle_3d_workspace.py` | `render_public_vehicle(sample_id)` loads records, chooses variant, declares `engineering_vehicle_3d`, validates selection IDs and maintains inspector/session state. Public workspace calls it before existing evidence tabs. No private endpoint/token. |
| `dashboard/vehicle_component/vehicle_bridge.js` | Parent `streamlit:render` args `{scene, selected_id}` -> renderer; selection -> `{id,event}` using Streamlit v1 messages. SVG-only args preserve the private 2D workspace. Sanitizes fallback SVG and allowlists outgoing IDs. |
| `dashboard/vehicle_component/vehicle3d.js` | `createVehicleRenderer(bridge)` returns `{update,resize}`; builds procedural decorative car plus record meshes, actual dependency lines, camera, OrbitControls, raycast picking and local UI controls. Same fingerprint/variant preserves scene resources and camera on reruns. |
| HTML/CSS/vendor/ASSETS.md | Local import map, accessible controls, responsive 390px/desktop layout, MIT Three.js 0.181.2 with matching core/OrbitControls and hashes. pyproject package-data includes all assets; no runtime CDN. |

Status originates from Python `verify`: affected failed records are failed; missing/unassessed references
remain unavailable; eligible modeled checks may be verified, not authorized. Context records do not obtain
an invented compatibility verdict. No JavaScript rule decides safety/fit. Mechanical layers have an explicit
empty state for these samples. Decorative geometry is not pickable and has no engineering metadata.

```mermaid
flowchart LR
    Catalog[Existing curated sample and provenance] --> Load[Typed visual baseline loader]
    Inputs[New fixed synthetic input artifact and manifest] --> Load
    Load --> Domain[Existing vehicle view, verification and dependency graph]
    Domain --> Scene[Typed VehicleScene and unchanged twin fingerprint]
    Scene --> Python[Public Streamlit wrapper]
    Python -->|JSON, selected ID| Bridge[Existing component boundary extended]
    Bridge --> Render[Local Three.js meshes and camera controls]
    Render -->|Allowlisted ID, event| Python
    Python --> Inspector[Actual record, findings and relationships]
    Bridge -->|Initial WebGL or asset error| SVG[Selectable SVG fallback]
```

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit Python
    participant Adapter as Scene and domain adapters
    participant Frame as Bridge and Three.js
    User->>UI: Open public sample and variant
    UI->>Adapter: Load fixed synthetic records and compute view
    Adapter-->>UI: Typed scene, actual findings and provenance
    UI->>Frame: scene JSON and selected_id
    Frame->>Frame: Build meshes; render on updates and controls
    User->>Frame: Raycast or list-select record marker
    Frame-->>UI: id and event counter
    UI->>UI: Allowlist ID, update session, rerun inspector
    UI->>Frame: Same scene with new selected_id
    Frame->>Frame: Preserve camera and geometry; update selection
```

Errors: tampered/unknown visual inputs fail closed with a public unavailable message; no MongoDB fallback.
Absent inspector fields explicitly say unavailable. Initial WebGL/module failure shows a sanitized selectable
SVG, not false 3D success. Context loss currently requests reload; a seamless mid-session SVG transition
is not claimed. Scene resources are disposed on change and renderer/controls on pagehide. Pixel ratio is
capped at 1.5; render-on-event avoids an idle animation loop. This is a small illustrative one-fleet scene.

Tests: `tests/unit/test_vehicle_scene.py` covers typed integrity/provenance/detached data, unchanged twin
fingerprints, actual edges/findings, missing references, variant scope and pinned assets. Existing
test_vehicle/test_public_samples/test_dashboard retain legacy behavior. `tests/browser/test_vehicle_3d.py`
uses opt-in isolated Windows Edge/CDP, actual WebGL and synthetic loopback fixtures; fallback checks do
not substitute for a rendered scene. Installed-wheel/public Streamlit smoke checks were also performed.
These are local/emulated results, not new hosted login, MongoDB, live provider or physical device evidence.

## 12. Testing and deployment as separate evidence layers

Read pyproject.toml, requirements.txt/lock, .github/workflows/ci.yml, render.yaml, docker-compose.yml and
the cloud runbook. Packaged imports/assets, local pure functions, mocked providers, real disposable MongoDB,
real browser WebGL and actual hosted Auth0 each prove different things. None can silently stand in for another.

The Phase 0 run on 2026-11-29 passed 213 selected tests. The 735-pass/one-provider-skip result and 12 real
MongoDB cases are historical November 14 evidence. Current hosted login, broad device/performance coverage
and live LLM acceptance are not established. Phase 1's measured local browser evidence is recorded above;
it does not close those separate gates.

## Update rule

For each approved phase, revise only affected component sections, add new real interfaces/tests, and update
diagrams when communication changes. Keep future paths in explicitly planned sections until implementation
and verification justify moving them. Record a dated correction in DEVELOPMENT_LOG rather than hiding a
previously inaccurate claim. The final handover must use the then-current source and actual release evidence.


### Phase 1 evidence correction

The Phase 0 renderer proposal is implemented only to the Phase 1 boundary described above. Original
audit and dated log entries remain historical. Existing source/target comparisons, what-if and simulation
engines are reusable but are not connected as new 3D comparison/editing/playback features in this phase.


## 13. Phase 2 read-only 3D comparison — actual interfaces

| Path | Purpose, input/output, dependencies and failure handling |
|---|---|
| app/demo_scenarios.py | `load_vehicle_pair(sample_id) -> (source, target)` reuses the two fixed typed baselines and verifies source_records_sha256 as well as the existing target/manifest checks. Unknown IDs/integrity mismatches fail closed; no DB fallback. |
| dashboard/vehicle_comparison.py | `build_vehicle_comparison(source, target, variant_id, synthetic=...) -> VehicleComparison`; validates detached Dataset records, unique identities and <=128 records per side. Unknown variants fail. `ComponentComparison` provides records, membership, state, exact differences, side-specific findings and provenance paths. |
| Existing pure domain boundary | An internal deterministic EngineeringProposal/RecordChange delta calls `assess` for existing reverse-dependency paths and truncation. No storage/authorization/application is involved. `build_twin`/`compare_twins` directly determine each displayed fingerprint and exact differences; no domain engine is changed. `_difference_ids` associates those authoritative paths with marker IDs, not compatibility conclusions. |
| dashboard/vehicle_scene.py | Backward-compatible SceneNode change_state/present_in_view/differences/impact_paths defaults; VehicleScene view_id is a separate presentation hash. It invalidates overlay mesh caches without changing the engineering fingerprint. A removed variant has an explicit unavailable fingerprint instead of fabricated data. |
| dashboard/vehicle_3d_workspace.py | Selects Source/Migrated target/Difference overlay/Side-by-side, shares selected ID and displays original/target records and membership, exact paths, separate findings, exposure and bounds. Uses fixed synthetic inputs only. Private reviewer workflows remain untouched. |
| vehicle_bridge.js | Creates at most two renderer instances in one iframe; uses unique target-* IDs and scoped data-control names. Shared selection remains ID-allowlisted. Camera position/target/preset forwarding stays in the iframe, guarded against feedback; the sync checkbox supports unlink/relink. Legacy SVG remains supported. |
| vehicle3d.js / vehicle3d.css / index.html | `createVehicleRenderer(bridge, root)` returns update/resize/state/applyCamera. Each renderer has its own controls/meshes/resources. Change outlines and explicit ghosts supplement existing verification fill. Both roots receive scoped CSS; <=1000px stacks scenes. Selection reruns preserve camera; mode changes reuse instances. |

```mermaid
flowchart LR
    Pair[Fixed synthetic source and target plus existing provenance] --> Load[load_vehicle_pair]
    Load --> Adapter[build_vehicle_comparison]
    Adapter --> Twin[Existing build_twin and compare_twins]
    Adapter --> Pure[Existing assess and dependency paths]
    Twin --> Result[Typed source target overlay and component evidence]
    Pure --> Result
    Result --> UI[Public Streamlit wrapper]
    UI --> Bridge[One iframe with allowlisted selection]
    Bridge --> Source[Scoped source renderer]
    Bridge --> Target[Scoped target renderer]
    Source <-->|Optional local camera position and target| Target
    Bridge -->|Selected ID| UI
    UI --> Inspector[Source target records exact values findings and provenance]
```

A ghost means absent from that variant, not necessarily deleted globally. Missing references retain
unknown/unavailable status. Mechanical/BOM diff mapping uses existing product_structure paths and impact
provenance; no physical fit or compatibility is inferred from links. Existing traversal bounds (20 depth,
1000 entities) remain unchanged, and their truncated flag is surfaced. The adapter bounds records at 128;
it is not an arbitrary-fleet rendering service. Invalid schemas, duplicate IDs or unknown variants fail closed.

Tests: test_vehicle_comparison.py reuses test_mechanical's existing fixture, verifies immutable inputs,
authoritative hashes/paths, valid/incompatible software, membership additions/removals, ghosts, dangling
references, mechanical/BOM exposure, variant isolation, bad source provenance, traversal bounds and AppTest
view switching without HTTP. test_vehicle_3d.py preserves five Phase 1 browser cases and adds actual paired
scenes, sync/unlink/relink, unique IDs, selection, real CSS/layout, mode reuse and 390px stacking.

The API, reviewer authentication, MongoDB persistence/roles, twin serialization/fingerprints, domain
verification, migration/publication gates and original public artifact hashes are unchanged. No new API
or private job selection is introduced. Public scenario editing/expansion, playback and AI integration into
the 3D workspace remain later-phase work. Local tests do not establish hosted or physical-device acceptance.


### Phase 2 final local evidence

Seven browser cases passed in source and installed environments; actual installed Streamlit selection
and paired-view switching also passed. Source/Target base views hide absent-member ghosts/change
outlines; overlay/paired modes show the Python-derived changes. See the final dated development-log
addendum for measured results, helper failures and verification limits. Hosted acceptance remains separate.


## 14. Phase 3 public scenario branch — implemented interfaces

| Actual path/interface | Purpose, input/output, dependencies and errors |
|---|---|
| app/scenario_explorer.py | ScenarioDefinition/ScenarioOptions/ScenarioBundle/RecordedRuntime/MigrationPreview/ScenarioResult. `run_scenario(id, parameters, restore=False, expected_baseline_digest=None)` returns detached typed results; unknown IDs/fields, non-allowlisted values and stale digests fail closed. Existing assess/verify/compare_twin rules remain authoritative. |
| New public_data/scenario_bundle_v1.json and scenario_manifest_v1.json | Version 1.0.0 synthetic mechanical fixture plus recorded runtime evidence, exact origin paths and baseline digest association. `load_scenario_bundle` checks manifest hash, schemas, identities/bounds, mechanical verification and trace final-state consistency. No private DB fallback. |
| build_scenario_bundle(Path) | Offline build-only adapter of tests/unit/test_mechanical.py::mechanical_records and existing simulate(ticks=5,fault_at=2). Imported simulate only inside this build function. scripts/build_public_samples.py invokes it alongside unchanged original builders. Reproducibility/fixture parity are tested. |
| check_scenario_baseline(result) | Reloads trusted packaged input/checksum before displaying stored session results; rejects stale baseline/artifact association. No persistent proposal store exists here. |
| dashboard/scenario_workspace.py | `render_scenario_controls` selects case/allowlisted fields, makes pending changes explicit, assesses and restores. `_restore` is a before-widget callback that clears only disposable control state; it retains event deduplication so stale canvas clicks are not replayed. `render_scenario_evidence` exposes actual findings/paths/hashes and unchecked gates. |
| apply_recorded_runtime(comparison,result) | Only overlay nodes with kind hardware and an exact record.function event match receive final recorded states. Configuration findings, source/target scenes, change states and twin fingerprints remain intact. View hash is a separate idempotent presentation key. No runtime compatibility logic/animation is added. |
| vehicle_3d_workspace.py / public_workspace.py | Default archived comparison remains available without scenario buttons; opt-in scenarios share the same Phase 2 rendering/selection. Archived report tabs are explicitly separate from the active what-if result. |
| vehicle_scene.py / component JS and HTML | Optional runtime_state, unique illustrative marker rows for added mechanical/context nodes, diagnostics for actual presentation hashes and explicit status labels. No Three.js dependency or engineering serialization change. |

```mermaid
flowchart LR
    Catalog[Typed eight-case catalog and bounded controls] --> Run[run_scenario on copied baseline]
    Bundle[Hashed mechanical fixture and baseline provenance] --> Run
    Run --> Assess[Existing assess and dependency paths]
    Run --> Expected[Explicit hypothetical source expectation]
    Expected --> Preview[Existing verify and twin comparison record-check preview]
    Assess --> Result[Typed disposable ScenarioResult]
    Preview --> Result
    Result --> UI[Streamlit scenario controls and evidence]
    UI --> Compare[Existing Phase 2 comparison and 3D views]
    Trace[Packaged existing SimPy trace] --> Runtime[Exact hardware-function final-state overlay]
    Runtime --> Compare
    Compare --> Inspector[Actual records findings paths and labels]
```

Inputs are fixed synthetic baselines (13 electronic, 17 mixed records), not arbitrary uploaded JSON.
Runtime trace is bounded to 64 events and a fixed model/variant/tick/fault tuple. Existing graph traversal
bounds apply. Public buttons never call private FastAPI, repository writes, LLMs or simulation execution.
MigrationPreview explicitly excludes source-row provenance, staging digest/locks, identity and publication;
passing it is not a migration approval. The selected-variant visualization is narrower than the preview's
all-variant record checks. Unknown values remain unassessed; no fit/strength/telemetry claim is made.

Tests: test_scenario_explorer.py covers all eight deterministic outcomes, strict controls, copy/session
isolation, exact fixture/trace parity, tampering, stale association, reset, original versus updated source,
real engine rules/paths, and runtime/configuration separation. test_vehicle_3d.py adds eight real WebGL
scenario cases to the existing seven; mechanical layers/selection and actual runtime colors are checked.
Unit HTTP/simulation guards are mocked boundary checks; browser rendering is actual local WebGL. Hosted,
live-provider, real MongoDB and physical device acceptance are separate and not inferred from these tests.


### Phase 3 final evidence and trace scope — 2026-12-01

Latest focused suite: 34 passed after adding the explicit F0000-standard trace association/refusal
regression. Source and installed WebGL suites each passed the same 15 cases. Actual installed Streamlit
edit/assess/reset/runtime and touring-unassessed acceptance passed. Runtime association requires both
the exact recorded variant and an explicit matching hardware-function event; shared function names alone
are insufficient. See DEVELOPMENT_LOG for overlapping run counts, commands and external limits.


## 15. Phase 4 recorded playback — actual components and data flow

| Path/interface | Purpose, inputs/outputs, dependencies, errors and tests |
|---|---|
| app/playback.py | TraceData/Recording/PlaybackBundle, PlaybackEvent/SignalEvidence/PlaybackFrame/VehiclePlayback. build_playback_bundle(Path) is offline only; load_playback(normal or sensor-failure) returns detached baseline records and a typed presentation payload. Uses existing simulate only in builder, existing baseline loader/twin/digest and NetworkX for a possible declared topology path. |
| public_data/playback_bundle_v1.json and playback_manifest_v1.json | Separate version 1.0.0 synthetic normal/failure recordings. Manifest, source baseline digest, exact variant, model, fixed ticks/fault, event ordering/final consistency and unique recording IDs are validated. Unknown identifiers, malformed schemas or mismatched association fail closed; no private DB fallback. |
| dashboard/playback_workspace.py | render_playback_controls selects a fixed recording and states limitations; render_playback_evidence displays provenance and raw event evidence, including when WebGL fails. No backend/simulation/provider execution button. |
| dashboard/vehicle_3d_workspace.py | New Behavioral playback context constrains variant to the recording, sends playback JSON with the existing immutable configuration scene and preserves the existing comparison/what-if contexts. Inspector configuration data is explicitly separate from runtime state inside the panel. |
| vehicle_component/playback.js | createPlaybackController owns a local bounded clock, frame selection, play/pause/restart/seek/speed/status and history. It returns update/pause/refresh/state/dispose. Stable recording/baseline/variant cache key preserves clock on ordinary selection reruns; changed recording resets/pauses. No HTTP, simulation, compatibility or future-state prediction. |
| vehicle3d.js / vehicle_bridge.js | createVehicleRenderer adds setPlayback; bridge forwards only typed payload in the single-view context. paintPlayback maps provided states to hardware colors/outlines and provided signal network_path to illustrative lines. Unknown/no-event entities say runtime-unassessed. No configuration payload is rewritten. Controller disposal, rAF cancellation, route/marker resource release, visibility pause and context-loss pause bound work. |
| index.html / vehicle3d.css / ASSETS.md | Scoped accessible controls, timestamp/status, scrollable evidence table and responsive styling; local module/JSON packaging uses existing globs. No external CDN, new dependency, OEM texture or physical geometry animation. |

```mermaid
flowchart LR
    Build[Offline existing SimPy model] --> Artifact[Two recorded traces and manifest]
    Artifact --> Load[load_playback validates identity and baseline]
    Load --> Frames[Python precomputed frames and evidence IDs]
    Load --> Paths[Observed model reads plus possible declared routes]
    Frames --> UI[Public Streamlit playback context]
    Paths --> UI
    UI --> Clock[Local browser replay controller]
    Clock --> Render[Existing Three.js renderer]
    Clock --> History[Recorded event history and model time]
    History -->|Allowlisted record ID| Inspector[Python configuration inspector]
```

```mermaid
sequenceDiagram
    participant User
    participant UI as Streamlit Python
    participant Loader as Typed playback loader
    participant Frame as Existing iframe and renderer
    User->>UI: Select recorded case
    UI->>Loader: Fixed ID, no live execution
    Loader-->>UI: Checked baseline, events, frames, evidence
    UI->>Frame: Same configuration scene plus playback payload
    User->>Frame: Play, pause, seek or change replay speed
    Frame->>Frame: Select recorded frame; update state and route presentation
    User->>Frame: Inspect event record
    Frame-->>UI: Existing selected ID message
    UI->>Frame: Rerender same recording and selected ID
    Frame->>Frame: Preserve clock; refresh selection
```

Observed signal matching uses the explicit fictional-speed-brake-v1 upstream contract, same timestamp,
ACTIVE producer/receiver and equal recorded value. A route is derived from declared undirected topology;
the model does not record packet routing, hop processing or latency. Unsupported reads are unassessed,
not fabricated. Failed/degraded events retain their own states and do not create signals.

Limits: exactly two recordings, 28 events/seven frames each, <=64 trace events, times <=10, one exact
recorded variant; public source is the fixed 13-record baseline. No arbitrary trace upload, dynamics,
live telemetry, public simulation execution, approval or publication. Full page/iframe recreation can reset
the browser-local replay clock; it is not persisted engineering history. Mid-session GPU recovery still
requires reload. Tests are local Windows Edge and emulated touch/layout, not all hosted/device coverage.

Relevant tests: test_playback.py covers exact existing model/Phase 3 trace parity, artifact reproduction,
no future state, event/value/path provenance, actual fault time, no fake post-fault signal, strict failures,
detached loads and guarded public AppTest. test_vehicle_3d.py adds two playback cases to the existing 15:
play/pause/end/restart, speed/scrub, history selection without clock reset, actual colors versus config,
route toggle, clean exit and mobile. Installed-wheel/native Streamlit acceptance is separately logged.


## Phase 5 partial checkpoint — archived assistant and live boundary

`dashboard/engineering_assistant.py` imports `app.public_samples.load_sample` and
`dashboard.vehicle_scene.SceneNode`. `finding_links(sample_id, nodes)` returns sorted record IDs per
finding, intersecting explicit affected_records with actual visible records whose id/kind match the node.
Unknown sample IDs propagate the existing loader error; missing record payloads cannot become links.
`render_engineering_assistant` renders public allowlisted report fields. Its `_inspect` callback updates
only the existing `public-3d-component` session key from a locally allowlisted selection.
`dashboard/vehicle_3d_workspace.py:render_public_vehicle` invokes it before the inspector widget in
Recorded migration comparison only. No public HTTP/model/database call or new backend API is introduced.

```mermaid
flowchart LR
  Snapshot[Hashed public snapshot] --> Loader[load_sample]
  Loader --> Panel[Archived assistant panel]
  Scene[Actual visible SceneNode records] --> Links[finding_links]
  Loader --> Links
  Links --> Selection[Allowlisted record selection]
  Selection --> Inspector[Existing 3D inspector and highlight]
```

Live path remains `LLMInvestigator.extract -> decide -> deterministic tools -> summarize -> report`
in `app/investigation.py`, with Pydantic contracts and strict citation validation. The actual local
Ollama smoke retrieved no evidence. Separate extraction passed schema validation; separate planning
failed schema validation. Raw rejected response is unavailable, so the exact malformed field is not
established. No fallback fabricates evidence or approval. No provider or prompt change was made.

Tests: `tests/unit/test_engineering_assistant.py` checks links and Streamlit selection; public sample
and vehicle comparison regressions passed (78 combined). `tests/live/test_investigation_live.py`
remains a failed live acceptance gate; its assertion now reports missing conditions. Mypy passed the two
dashboard files. New selection behavior has not received native browser/hosted acceptance in this phase.


## Phase 5 continuation: planner arguments and observation boundary

`app/investigation.py:ToolCall.arguments` rejects entity_id on dataset tools. A new actual Ollama
reproduction returned `verify + F0000-brake` at calls[0], which failed with value_error. Parsing could
represent this object; semantic validation correctly rejected it. The old response was not retained,
so this is a recorded reproduction, not a recovered historical response.
The JSON schema does not express that Python cross-field invariant.

`LLMInvestigator.extract/decide` prompts now clarify conditional needs and exact tool arguments.
No executor, state schema or citation rule changes. Tests in test_investigation_llm.py preserve the
rejection. `tests/live/conftest.py` wraps actual provider methods solely to record validated structured
outputs, error locations/types and elapsed time for generated synthetic inputs. It never replaces
provider results with canned responses and does not record credentials, request headers or hidden
reasoning. New opt-in cases live in `tests/live/test_phase5_acceptance.py`.

```mermaid
sequenceDiagram
  participant I as Intake
  participant S as InvestigationState
  participant P as Planner
  participant V as Pydantic
  participant T as Deterministic tools
  I->>S: extracted targets and needs
  S->>P: evidence, attempts, unresolved targets, bounds
  P->>V: proposed calls and rationale
  alt valid call
    V->>T: allowlisted read-only call
    T->>S: evidence ID, result and provenance
  else invalid argument combination
    V->>S: partial status and sanitized failure
  end
```
No pending call executes after validation failure. Synthesis independently validates citations; human
approval/promotion remains a separate authenticated boundary.



### Phase 5 execution-setting correction

Actual live mapping/repair calls used hardcoded timeout45s and one SDK retry despite configured
timeout120s/retries0. Their first live calls timed out; no valid mapping/repair response was received.
`app/llm_config.py:execution_settings` now supplies all three existing wrappers with the same validated
timeout (1–120s), SDK retries (0–2) and max_tokens (128–8192); defaults are 45s, one retry and 2048 tokens.
Mapping/repair previously had no explicit output-token cap. No execution bound was removed or made
unbounded. Mapping graph attempts remain separately bounded at 1–5, and validation/human escalation
remain intact. Ten focused settings cases passed as part of a 138-test regression run.

The focused live repair acceptance uses the actual generated brake record, applies only source-field
restoration to a detached candidate and validates the reassembled full dataset. This reduces irrelevant
provider payload, not engineering validation. It does not claim large/full-dataset LLM support. Earlier
full-payload timeouts remain recorded. A transport-failure assertion now accepts either timeout or
connection failure while still requiring a partial report, zero evidence and human review.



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

app/oidc_auth.py _rejection_reason maps pinned PyJWT InvalidIssuedAtError to invalid_iat_type and
distinguishes ImmatureSignatureError's fixed iat/nbf variants internally. DecodeError's fixed exp/nbf
type variants map to their respective codes. OIDCValidator._validate splits the original combined
timestamp predicate into the same ordered nbf/iat/exp type gates and lifetime gate. No interface,
JWT decode options, key fetching, caching, API dependency or authorization flow changed.
tests/unit/test_oidc_auth.py uses synthetic signed tokens and FrozenDatetime to prove exact acceptance
and rejection boundaries without accessing real users or tokens. Dependency upgrades must recheck
fixed-message mapping; unfamiliar future-time errors fail closed with a generic timestamp label.
