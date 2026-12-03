# Interview preparation and phase learning summaries

Source baseline: c191032, 2026-11-29. Answers describe the actual implementation. Study source/tests and
practice first; these answers are not proof that you personally wrote code or have mastered it.

Honest opening: **“AutoPLM Twin is an AI-assisted synthetic automotive engineering prototype. It preserves
source records, stages a migration, checks deterministic engineering rules and configuration twins, and
requires authenticated human decisions before publication.”** Describe personal contributions/study only
when you actually performed them. Do not claim real OEM integration, validated physics or completed 3D.

## Beginner questions

**1. What is the project solving?**
A schema-valid migration can still describe an invalid product. The project demonstrates preserving source
meaning, relationships and variant configurations rather than merely copying fields. See models.py/service.py.

**2. What is the difference between a record schema and an engineering rule?**
A schema checks data shape/types; a rule checks supported relationships and constraints. A Software object
can be syntactically valid while its supported hardware revisions exclude the installed ECU. Read
app/models.py and app/verification.py together.

**3. What is the digital twin here?**
A selected-variant configuration snapshot, not a live physical replica. build_twin connects recorded ECUs,
software, platform and supported product structure. SimPy adds fictional signal/state behavior, not physics.

**4. Why are there both FastAPI and Streamlit?**
Streamlit builds interactive pages; FastAPI exposes protected use cases and validates requests/identity.
Server-side authorization is required even if Streamlit hides a control. See dashboard HTTP calls and api.py.

**5. Why use MongoDB?**
The existing application stores document-shaped source/staging/jobs/reports and uses unique indexes and
atomic conditional updates. This is an observed fit, not proof that SQL could not work. See repository.py.

**6. Does an accepted AI recommendation approve a vehicle change?**
No. ACCEPT means further engineering consideration. Publication still has separate authenticated explicit
promotion and fresh validation. See InvestigationReviews.decide and MigrationService.promote.

## Intermediate technical questions

**7. How does the mapper avoid executing generated code?**
The plan is typed data describing allowlisted transformations, validated against records. It does not evaluate
arbitrary model-generated Python. See MappingPlan, transform and validate_plan in app/mapping.py.

**8. Why use an independent source adapter?**
Reusing the exact mapper as the only expected-value calculator could confirm its own bug. normalize_source
implements the supported A/B meaning separately, while sharing canonical contracts. See test_source_adapters.py.

**9. Why is a fingerprint not enough to explain a change?**
It can detect changed canonical content, but cannot tell which field changed or whether the change is valid.
compare_twins reports before/after values and paths; engineering verification supplies separate findings.

**10. Why a MultiDiGraph, and which direction do edges point?**
Dependent -> dependency. A multigraph preserves distinct relationship kinds/provenance between the same
entities. Reverse traversal finds potential dependents, with variant context and bounds. See dependencies.py.

**11. How is a stale what-if proposal detected?**
The proposal carries a baseline digest. assess validates a copied baseline and compares the digest before
applying whole-record operations. It returns stale rather than applying a proposal to a changed baseline.

**12. How are duplicate/conflicting review decisions prevented?**
A conditional atomic update requires a pending report, unchanged report digest and empty decisions. Once
one writer commits the terminal decision, another cannot match the preconditions. Read investigation_review.py.

**13. Why do some upserts need INSERT and UPDATE privileges?**
An upsert might update an existing row or insert a new one, even if its update expression uses $setOnInsert.
The policy initializer now uses insert_one and preserves duplicate policy for validation; roles reflect that.
See SecurityStore.initialize and test_atlas_roles.py.

**14. How are LLM statements grounded?**
Typed tool evidence has IDs/provenance/classification. Synthesis citations must resolve to existing supported
evidence. Missing reasoning is not relabeled as grounded; exposure cannot become compatibility by assertion.
Read grounded_conclusions/citation_candidates and the investigation reliability tests.

## Architecture questions

**15. Walk through one migration request.**
API authentication/limits -> MigrationService -> source capture -> bounded mapping -> typed staging ->
independent source reconciliation + verify + twins -> persisted validation. Explicit promotion separately
rechecks digest/current validation and commits a checked publication manifest.

**16. How can partial publication copies remain invisible?**
The approved reader requires approved job status plus matching count/digest and source integrity. Copied
entity rows alone do not constitute a committed baseline. This depends on consumers honoring that reader.

**17. Where does authorization live?**
FastAPI dependencies verify the access token and current issuer/subject reviewer grant before private routes.
Streamlit visibility is supplementary. A supplied actor, email or profile role is not authority. Read review_auth.py.

**18. How do public snapshots avoid leaking private data?**
Known catalog IDs resolve packaged allowlisted synthetic JSON and checked hashes; there is no arbitrary
database lookup fallback. Public UI reads those resources directly. See public_samples.py and its tests.

**19. How does the current vehicle UI talk to Python?**
Python sends SVG to a Streamlit iframe; JavaScript posts a selected record ID back; Python checks/updates
session state and rerenders the inspector. HTTP to FastAPI is a separate boundary. There is no 3D renderer yet.

**20. Why does a compatible software update sometimes still fail migration?**
Engineering compatibility and source fidelity are independent. A target-only change can be compatible but
differ from captured source. Existing expected-update tests set consistent expectations before ingestion;
they do not loosen promotion or rewrite historical source records afterward.

## Debugging scenarios

**21. The public deployment displays tables, not a 3D vehicle. Where do you start?**
Trace streamlit_app.py's public branch to public_workspace.py. It has no renderer call; existing vehicle UI
is private SVG and no Three.js assets exist. A restart alone cannot create missing implementation. Distinguish
this source finding from an unverified claim about the exact current deployed revision.

**22. Startup fails with a generic security RuntimeError. What evidence is safe to inspect?**
The startup_failed log's constant stage and exception class, configuration presence and documented permission
matrix. Never print URIs/tokens or weaken the interlock. See startup_diagnostics.py and startup tests.

**23. A reviewer gets 401, then another account gets 403. Are these the same problem?**
No. 401 points to authentication/token checks; 403 means a valid identity lacks required permission. Check
audience/issuer/expiry/azp/scope without exposing a token, then the approved issuer/subject grant.

**24. A proposed mechanical revision changes unrelated variants in the UI. What would you test?**
Check variant membership and path context in the payload, then vehicle_view and traversal—not just colors.
Use copied records and the existing test_what_if.py/test_vehicle.py variant-isolation regressions.

**25. A worker crashes and capacity stays blocked. Should you clear every lock?**
No. Confirm affected workers are stopped, inspect exact owner and use audited recovery with appropriate
operator credentials. Automatic clearing can permit overlapping work. Never delete audit/history to retry.

## Design trade-off questions

**26. Why recommend Three.js instead of Plotly for Phase 1?**
The requirement needs a scene hierarchy, mesh picking/material opacity/explosion and interactive camera
control, not just a plotted graph. Three.js inside the existing component fits that proposed responsibility;
Plotly remains useful for current charts. This is a proposal, not an already implemented comparison benchmark.

**27. Why not compute compatibility directly in JavaScript for faster color changes?**
That would duplicate rules and risk diverging from authoritative results. Python should compute status,
findings/differences/paths; JavaScript should handle visual transforms and selection. Browser camera work
need not trigger a new engineering validation for every pointer movement.

**28. Why no automatic engineering approval from the AI?**
Typed/grounded output can still be incomplete, synthetic or wrong. Deterministic checks, baseline integrity,
authenticated identity and explicit human decisions answer different questions. None should be replaced by
a model's confidence statement.

**29. Why not claim passing unit tests prove the hosted login works?**
Mocked tokens/providers/HTTP cannot test actual account settings, callback cookies, network policy or deployed
revision. Real database, browser, hosted and live-model acceptance each need their own recorded evidence.

**30. What would you change before using this for real vehicle engineering?**
Start by defining validated engineering contracts/data rights, real adapters, physical/safety requirements,
tenant authorization, operational recovery/audit controls and measured acceptance. Do not claim the prototype
already supplies them or that a more realistic model alone would certify engineering correctness.

## Phase 0 learning summary

### 1. What we built

An audit and gated implementation proposal, not a 3D feature. It identified the actual source paths and
which existing domain components can be reused. See docs/PHASE0_3D_AUDIT.md.

### 2. Why we built it

To avoid rebuilding working backend logic or assuming a deployment restart could expose nonexistent 3D.
The mandatory 3D requirement needs both a renderer and safe public integration.

### 3. How it works, step by step

Trace the public navigation branch; follow the snapshot loader; inspect the separate private SVG component;
compare available data with required 3D inputs; identify reusable computation; define a visual contract and
browser acceptance gates; stop for approval before implementation.

### 4. Files to study

dashboard/streamlit_app.py -> public_workspace.py -> app/public_samples.py; then
dashboard/vehicle_workspace.py -> vehicle.py -> vehicle_component/index.html. Finally read
app/twin.py, dependencies.py and what_if.py with their tests.

### 5. Important interfaces

render_public_workspace, load_catalog/load_sample, render_vehicle, vehicle_view/vehicle_svg,
build_twin/compare_twins, build_dependency_graph/reverse_dependencies, EngineeringProposal/assess.
No Three.js class or scene module exists in this baseline.

### 6. Data flow

Public: packaged sample -> validated allowlisted model -> Streamlit tabs. Current private vehicle: authorized
records/copy -> Python view model/SVG -> iframe -> selected ID -> Python inspector. Proposed 3D adds a
renderer and typed scene payload without changing the backend's authority.

### 7. Concepts to learn first

Python dictionaries/copies, JSON/schema validation, HTTP versus component messages, Streamlit reruns,
graphs/provenance, typed view models and the difference between visualization and engineering decisions.

### 8. Five practical exercises to attempt yourself

1. Draw the public and private request paths on paper; mark where authentication is required and explain why.
2. In a scratch file under ignored artifacts/, generate one synthetic fleet and list record IDs/kinds. Do not
   modify source, production records or real configuration. Explain which proposed meshes would be decorative.
3. Deep-copy those records, change a brake revision and inspect verify/compare_twins output. Identify one
   exact before/after path and distinguish a difference from a compatibility finding.
4. Read test_vehicle.py and predict which variant will show a mechanical part before running its unit test.
   Compare your prediction with applicability/provenance in the fixture, not with guessed physical placement.
5. Propose a scene-payload sketch with record ID, verdict, change state, evidence IDs and unassessed flags.
   Explain why color, camera position and an LLM recommendation cannot be authorization fields.

These are suggested exercises, not completed activities. Use copied synthetic data and local tests only.

### 9. Interview questions to answer

Why does the public page not show a vehicle? What exactly does the existing iframe return? Why cannot
summary hashes reconstruct full engineering records? How would Three.js reuse domain results without
reimplementing compatibility? Which browser tests must pass before claiming a functional 3D feature?

### 10. What to explain without Codex

Sketch the implemented public/2D paths, locate their source files, explain missing 3D versus stale deployment,
identify the reusable domain functions and separate implemented/mocked/planned/externally gated claims.
Being able to say why a proposed integration is safe is more important than memorizing every method name.

## Learning-documentation setup summary

1. **What:** five persistent learning files plus repository maintenance guidance.
2. **Why:** convert source/test evidence into an incremental, honest study path.
3. **Steps:** inspect baseline -> explain concepts -> trace interfaces -> record decisions/history -> add practice.
4. **Files:** begin PROJECT_LEARNING_GUIDE, then deep dive, log, decisions and this question bank.
5. **Interfaces:** documentation references existing functions; no new product class/function was implemented.
6. **Flow:** source and measured evidence -> explanations/diagrams -> exercises -> your own checked explanation.
7. **Prerequisites:** Python basics, JSON, functions/classes and simple HTTP before tokens/graphs/orchestration.
8. **Exercises:** attempt the five Phase 0 exercises above; mark only the ones you actually completed.
9. **Questions:** answer beginner questions 1–6, then trace one architecture answer into its test.
10. **Independent goal:** explain one end-to-end request accurately and state its limits without reading an AI answer.

## Future phase summaries and final handover

Append a new phase-labeled section using the same ten headings as Phase 0. Include 3–5 safe exercises
matched to real new code, not generic technology trivia. Never silently replace earlier questions/answers;
date corrections when source semantics change.

At project completion create a final structured roadmap that links fundamentals -> source -> tests -> actual
browser/provider/deployment evidence -> independent explanation. For each stage record a practical task,
an explanation checkpoint and known limits. Include a blank owner self-assessment checklist rather than
claiming mastery, independent authorship or a fully accepted release on the owner's behalf. Final handover
is not complete while mandatory release gates remain unverified.


## Phase 1 learning summary — interactive 3D explorer (2026-11-29)

### 1. What we built

An actual local-browser Three.js passenger vehicle in the public Streamlit page: camera controls,
record picking/search/hover, body opacity/layers/explosion, a real engineering inspector and SVG fallback.
AI-assisted implementation is locally verified; hosted deployment and later phases remain unverified/planned.

### 2. Why we built it

Tables and a private 2D schematic could not explain the public vehicle configuration visually. The new
adapter makes existing deterministic engineering evidence inspectable without creating a public database gateway.

### 3. How it works step by step

Choose a curated sample -> validate fixed synthetic input hashes -> select a real variant -> call existing
domain functions -> build typed scene -> send JSON into iframe -> draw meshes -> raycast/list-select ID ->
validate ID in Python -> rerun actual inspector while preserving camera. Presentation never applies a change.

### 4. Files to study

app/demo_scenarios.py; dashboard/vehicle_scene.py; dashboard/vehicle_3d_workspace.py;
dashboard/public_workspace.py; dashboard/vehicle_component/{index.html,vehicle_bridge.js,vehicle3d.js,
vehicle3d.css,ASSETS.md}; tests/unit/test_vehicle_scene.py; tests/browser/test_vehicle_3d.py.

### 5. Important functions and classes

VehicleBaseline/VehicleBaselines and load_vehicle_baseline validate input; SceneNode/VehicleScene and
build_vehicle_scene shape the payload; render_public_vehicle owns Streamlit state; createVehicleRenderer
owns scene/camera/resources; renderer update/present/hit manage record meshes, selection and raycasting.
Existing verify/build_dependency_graph/vehicle_view remain the engineering authorities.

### 6. Data flow

Packaged synthetic records + manifest + original sample provenance -> Python domain results -> scene JSON
-> local Three.js iframe -> selected ID/event -> validated Streamlit session state -> record inspector.
Neither an access token nor MongoDB URI belongs in this flow. Legacy SVG uses the same message boundary.

### 7. Concepts to learn first

Python lists/dictionaries, Pydantic validation, canonical SHA-256, copies/immutability, HTTP versus iframe
messages, Streamlit reruns/session state, JavaScript modules, scene/mesh/camera, raycasting and test evidence layers.

### 8. Five safe practical exercises

1. Trace F0000-brake from the fixed JSON through SceneNode into its mesh; explain each field's origin.
2. On a copied synthetic list, remove a referenced ECU and inspect the explicit unavailable marker/findings.
3. Select gateway, move the camera and select brake in the inspector; observe camera persistence and IDs.
4. Change only a local presentation color or camera preset and explain why the Python fingerprint stays unchanged.
5. Run the focused tests; then simulate unavailable WebGL in the opt-in browser test and explain why SVG passing alone is insufficient.

These exercises are proposals for you, not claims you have completed them. Do not use private/production data.

### 9. Interview questions and source-grounded answers

- **Beginner: Is the 3D car the digital twin calculation?** No. Python constructs/hashes the configuration; Three.js renders a typed presentation of records and computed findings.
- **Intermediate: How do clicks reach Python?** Raycasting/list selection yields a known ID; the Streamlit v1 component returns `{id,event}`. Python allowlists IDs, updates session state and reruns the inspector.
- **Architecture: Why no public backend query?** Packaged synthetic records are integrity-checked and bound to the existing sample provenance. Public browsing cannot select arbitrary private MongoDB records.
- **Debugging: Why might selection A stop working after selecting B in Python?** A renderer that deduplicates against its last emitted ID can reject a valid repeated A. Compare against current selected ID; the regression exercises A -> Python B -> A.
- **Trade-off: Why procedural Three.js rather than Plotly/OEM CAD?** It meets mesh picking/camera/layer controls within the existing iframe, avoids another framework and licensing ambiguity, but needs GPU lifecycle/browser checks and is not accurate CAD.
- **Security: Does green mean approved?** No. Existing modeled checks can pass; no UI interaction can grant reviewer roles, approve publication or establish physical safety.
- **Testing: What remains unproven?** Actual hosted new-renderer delivery/login, Safari/Firefox, physical touch devices, fleet-scale performance and seamless recovery from mid-session WebGL context loss.

### 10. What to explain without Codex

Sketch the end-to-end record -> scene -> mesh -> selected ID -> inspector flow. Locate the source and tests,
explain decorative versus modeled entities and verdict versus selection, justify fixed public data and local
vendor packaging, distinguish local browser evidence from hosted acceptance, and state why later phases need approval.


## Phase 2 learning summary — source and target 3D comparison (2026-11-29)

### 1. What we built

Read-only Source, Migrated target, Difference overlay and Side-by-side modes, precise component evidence,
membership-aware ghost markers, camera linking and responsive stacking. AI-assisted implementation is
locally verified; no deployment or subsequent phase was started.

### 2. Why we built it

A single vehicle shows a configuration but not what migration changed. Two linked views and exact paths
make actual differences inspectable without confusing exposure, compatibility and engineering approval.

### 3. How it works step by step

Choose existing sample -> check both packaged provenance hashes -> validate/copy records -> build real
twins and authoritative differences -> reuse pure assessment paths -> associate evidence with members ->
send source/target/overlay scenes -> render scoped views -> inspect the selected ID and before/after values.

### 4. Files to study

app/demo_scenarios.py; dashboard/vehicle_comparison.py; dashboard/vehicle_scene.py;
dashboard/vehicle_3d_workspace.py; dashboard/vehicle_component/{vehicle_bridge.js,vehicle3d.js,vehicle3d.css,
index.html}; tests/unit/test_vehicle_comparison.py; tests/browser/test_vehicle_3d.py.
Then trace unchanged app/twin.py, app/what_if.py and app/dependencies.py.

### 5. Important functions and classes

load_vehicle_pair validates input provenance. build_vehicle_comparison produces VehicleComparison and
ComponentComparison. compare_twins owns difference paths/values; assess supplies deterministic paths.
createVehicleRenderer(root) isolates each view; applyCamera handles guarded local sync; Python remains
authoritative for selected IDs and engineering evidence. Scene view_id is a presentation key, not a new twin fingerprint.

### 6. Data flow

Fixed source/target records -> existing twin/assessment functions -> typed comparison and record evidence
-> Streamlit iframe -> two scoped renderers -> allowlisted selected ID -> Python inspector. Camera changes
stay in the iframe. No token, API, MongoDB write, approval or proposal application is part of public comparison.

### 7. Concepts to learn first

Read-only copies, typed contracts, variant membership versus record existence, nested difference paths,
dependency traversal/provenance and bounds, DOM/CSS scoping, camera position/target, reruns and browser evidence.

### 8. Five safe exercises

1. Select revision drift and trace /nodes/F0000-brake/hardware/hardware_revision from compare_twins to the inspector.
2. Unlink cameras, choose different presets, then relink; explain why this produces no backend request.
3. In a copied fixture, remove an ECU from variant membership while retaining its global record; explain the ghost marker.
4. Change a copied mechanical part and matching BOM revision using the existing test fixture; trace assembly exposure provenance.
5. Run the deep-path truncation test; explain what incomplete exposure means and why it cannot grant approval.

These are proposed learning activities, not claims of user authorship or completed practice. Use copied synthetic data only.

### 9. Interview questions and grounded answers

- **Beginner: What is source versus target?** The source is the expected input configuration; target is the compared migrated configuration. The engine reports exact configuration differences, not physical behavior.
- **Intermediate: Is a changed version incompatible?** Not necessarily. Tests show a compatible version change still has a real twin difference; engineering findings and exact migration preservation are separate gates.
- **Architecture: Why an internal proposal?** It adapts a pair into the existing pure assess engine for deterministic dependency evidence. It is never stored, applied or treated as an authenticated reviewer decision.
- **Debugging: Why did camera re-link fail?** Renderer applyCamera expected position, while diagnostic state exposed camera. The bridge now maps fields explicitly and a browser regression tests unlink/relink.
- **Debugging: Why can a WebGL test pass while a panel looks broken?** Rendering triangles does not validate scoped CSS. Screenshot review found the target's renamed IDs missed styles; tests now assert target dimensions, bounded lists and background.
- **Design: Why separate outlines from fill?** Change/potential exposure is not the same as failed verification. Base status remains Python-derived; text/outlines describe the independent delta.
- **Safety: Does removal mean deleting a database record?** No. Membership can change while the record still exists globally. Public visualization is read-only and cannot publish or approve anything.
- **Limits: What remains unverified?** Hosted new-renderer delivery/reviewer acceptance, Safari/Firefox, physical mobile devices and broader performance. Public mechanical/scenario expansion, editable what-if and playback remain future work.

### 10. What to explain without Codex

Trace a configuration pair into exact paths and two meshes, distinguish a finding/difference/exposure/approval,
explain membership ghosts and provenance, show why camera sync is UI-only, locate tests that caught real
defects, and state which local results do not prove hosted acceptance.


## Phase 3 learning summary — isolated public what-if scenarios (2026-11-30)

### 1. What we built

Eight typed synthetic scenario choices, bounded version/revision/BOM controls, assess/reset, actual
configuration/impact evidence, a limited migration preview and recorded sensor-failure overlay. AI-assisted
code is locally tested; no live AI, publication, hosted acceptance or Phase 4 playback is claimed.

### 2. Why we built it

Comparison alone shows a difference; a safe experiment helps explain why a proposed configuration passes
or fails modeled checks and which dependencies need review, without touching approved engineering data.

### 3. How it works step by step

Select a known case -> load/check packaged inputs -> copy baseline -> validate controls -> build whole-record
proposal -> call existing pure assess -> compute reference-aware record preview -> render Phase 2 views and
provenance -> optionally overlay recorded hardware states -> reset the disposable result to baseline.

### 4. Files to study

app/scenario_explorer.py; app/public_data/scenario_{bundle,manifest}_v1.json;
dashboard/scenario_workspace.py; dashboard/vehicle_3d_workspace.py; dashboard/vehicle_scene.py;
tests/unit/test_scenario_explorer.py; tests/browser/test_vehicle_3d.py. Then trace unchanged app/what_if.py,
app/verification.py, app/twin.py and the existing tests/unit/test_mechanical.py fixture.

### 5. Important functions and classes

ScenarioDefinition, ScenarioOptions, ScenarioBundle, ScenarioResult, MigrationPreview, RecordedRuntime;
run_scenario/load_scenario_bundle/check_scenario_baseline; render_scenario_controls/_restore;
apply_recorded_runtime/render_scenario_evidence. Existing assess/verify/build_twin/compare_twins remain
engineering authorities; simulate is used only in offline fixture building, not by the public scenario runner.

### 6. Data flow

Versioned synthetic input + allowed controls -> copied candidate and typed proposal -> deterministic findings,
twins and dependency paths -> ScenarioResult in one Streamlit session -> existing 3D comparison/inspector.
Recorded events feed a separately labelled final-state overlay. There is no arrow to private database writes.

### 7. Concepts to learn first

Copies/immutability, Pydantic literals and extra-field rejection, baseline digests, source expectations,
potential exposure versus incompatibility, Streamlit callbacks/session state, recorded versus live execution,
and unit/mocked/browser/hosted evidence boundaries.

### 8. Five safe exercises

1. Choose compatible update, trace its original twin delta and explain the explicit updated hypothetical reference.
2. Change a version control without assessing; explain pending state, then assess and inspect the exact value.
3. Uncheck mechanical BOM alignment and trace the actual MECH_BOM_REVISION finding and assembly paths.
4. Restore the original baseline and prove candidate records equal baseline without any DB operation.
5. Inspect the recorded sensor/gateway states; explain why configuration can pass while behavior fails and why no software failure is inferred.

These are proposed activities with copied synthetic data, not claims you completed them or wrote the code independently.

### 9. Interview questions and grounded answers

- **Beginner: What does isolated mean?** Candidate records are copied, validated and kept in a session; the approved baseline and private DB are never modified.
- **Intermediate: How are edits bounded?** Known scenario IDs, field allowlists and strict Literal/bool options reject unsupported values/identity overrides; no arbitrary record upload or private route exists.
- **Architecture: Why does compatible update pass?** Its hypothetical expected release is explicitly updated. Original versus proposed still differs, and target-only drift against original source still fails.
- **Safety: Can the green preview promote a job?** No. It excludes row bindings, locks/digests, identity and publication; approval is explicitly unavailable and existing authenticated gates remain unchanged.
- **Debugging: Why did browser readiness fail?** Fixture metadata lived on the parent page, while the expression read the iframe global. The test now guards the correct parent and compares the actual presentation hash.
- **Design: Why a recorded runtime trace?** It reuses actual deterministic SimPy evidence without public execution or invented propagation. This phase shows final states, not animation or vehicle physics.
- **Testing: What proves this is real?** Pure results/fixture parity and AppTest cover logic/boundaries; actual WebGL cases render all eight payloads. Neither alone establishes hosted/provider/database/mobile-device acceptance.

### 10. What to explain without Codex

Trace one control into a typed proposal and real finding, distinguish original/hypothetical expected source,
draw the baseline-copy/session/render boundary, explain runtime versus configuration evidence, locate reset
and stale checks, and state why no public result can approve or publish an engineering change.


### Phase 3 follow-up question — 2026-12-01

**Why does a shared sensor ID not prove touring-variant behavior?** The trace was recorded for
F0000-standard. Matching functions/hardware do not establish a simulation result for another variant.
The presentation adapter checks ScenarioResult.runtime_variant and leaves touring unassessed. Trace
this guard and its regression before explaining runtime evidence in an interview.


## Phase 4 learning summary — recorded behavioral playback (2026-12-01)

### 1. What we built

Normal/fault recorded playback with play/pause/restart, timeline/speed, timestamps/history, record inspection,
actual hardware state colors/outlines and evidence-bound route highlights. AI-assisted implementation is
locally tested; no live simulation/provider, deployed acceptance or physical vehicle claim is made.

### 2. Why we built it

Configuration comparison cannot show how recorded synthetic behavior unfolds. Replay makes observed
initialization, active signals and failure/degradation inspectable without inventing engineering facts.

### 3. How it works step by step

Offline simulate -> typed hashed recordings -> load/check baseline/variant/model -> associate hardware IDs
-> precompute frames/evidence/routes -> send to iframe -> move browser clock -> select recorded frame ->
paint states/history -> inspect actual record -> pause/stop/dispose when leaving or ending.

### 4. Files to study

app/playback.py; dashboard/playback_workspace.py; dashboard/vehicle_3d_workspace.py;
dashboard/vehicle_component/playback.js, vehicle3d.js and vehicle_bridge.js; tests/unit/test_playback.py;
tests/browser/test_vehicle_3d.py. Trace unchanged app/twin.py::simulate and the two playback JSON resources.

### 5. Important functions and classes

TraceData/Recording/PlaybackBundle, PlaybackEvent/SignalEvidence/PlaybackFrame/VehiclePlayback;
build_playback_bundle/load_playback; createPlaybackController with advance/seek/play/pause/update/dispose;
renderer paintPlayback/setPlayback and existing selected-ID bridge. None is an engineering approval interface.

### 6. Data flow

Fixed recording + baseline digest -> actual hardware event identities -> deterministic frames -> Streamlit
component JSON -> local clock/state/routes/history -> selected ID -> Python inspector. No per-frame
backend request, MongoDB update, migration change or LLM decision occurs.

### 7. Concepts to learn first

Events versus snapshots, deterministic reducers, sorted timestamps, model time versus wall clock, source
provenance and hashes, requestAnimationFrame/cancellation, DOM text safety, render/resource lifecycle,
and configuration evidence versus runtime evidence versus authorization.

### 8. Five safe exercises

1. Seek 1.1 and match its 12 visible history events to the precomputed frame and three supported reads.
2. Seek failure to 3.1 and trace sensor FAILED/downstream DEGRADED; explain why fault_at=2 is not two seconds.
3. Inspect a history row, verify Python record selection changes, and confirm the paused clock/camera stay put.
4. Pause, restart and change speed; explain which state is browser-only and which values are recorded facts.
5. Trace one cyan route through the declared topology and explain why it is not a measured packet path or compatibility verdict.

These are proposed synthetic-data exercises, not claims of user completion or independent authorship.

### 9. Interview questions and grounded answers

- **Beginner: Does Play run SimPy?** No. The offline builder records existing simulate output; public Play advances a local clock over checked frames.
- **Intermediate: How do you avoid future/invented state?** Python precomputes latest recorded state/history up to each timestamp; the browser selects the most recent applicable frame without interpolating engineering facts.
- **Architecture: Why not update Python every frame?** Clock/control motion is presentation state; local rAF avoids redundant server work and keeps authorization/domain logic out of the renderer.
- **Debugging: Why did a fault-inspection test fail?** Search was intentionally preserved across identical scenes, so the requested record was filtered out. The test now uses search before selecting it; the app's search persistence was not weakened.
- **Debugging: Why could Restart show an ended label?** Button/status text was updated before seek changed time. Refreshing status after seek keeps the UI consistent with its paused clock.
- **Design: Why not animate packet travel?** The model records signal values and connectivity, not transport/hop timing. Highlights are explicitly illustrative declared routes backed by observed reads, not fabricated travel traces.
- **Safety: Can a verified configuration fail in replay?** Yes. The sensor-failure trace has a valid configuration but recorded runtime failure; findings, fingerprints, approval and publication remain unchanged.
- **Limits: What remains unproven?** Hosted/new-browser/physical-device coverage, real telemetry/physics and live-provider acceptance. No automatic approval, live public simulation or arbitrary trace editor exists.

### 10. What to explain without Codex

Draw recording -> frames -> browser clock -> 3D state/history -> record inspection. Explain integrity and
variant binding, real versus illustrative signals, pause/disposal, unchanged fingerprints/authorization,
and why local WebGL success cannot establish vehicle safety or hosted acceptance.


## Phase 5 partial checkpoint learning summary — 2026-12-01

### 1. What we built
A public archived Engineering AI Assistant panel and two focused tests; diagnostic context in the live
evidence assertion. Actual local live verification was attempted and failed, not completed.

### 2. Why
Make existing engineering evidence inspectable without inventing AI activity or allowing public execution.
Measure whether a real provider meets existing contracts rather than treating mocks as acceptance.

### 3. Step by step
Load the hashed sample; show objective/status/recommendations; intersect explicit findings with actual
visible records; select a linked ID; update the existing inspector. Separately, live extraction proposes
targets, planning proposes tool calls, deterministic tools retrieve evidence, synthesis must cite it.
The measured local run did not complete this live evidence path.

### 4. Files to study
dashboard/engineering_assistant.py; dashboard/vehicle_3d_workspace.py; app/public_samples.py;
app/investigation.py; app/agents.py; app/resolution.py; tests/unit/test_engineering_assistant.py;
tests/live/test_investigation_live.py.

### 5. Important functions/classes
finding_links, render_engineering_assistant, _inspect, SceneNode, LLMInvestigator, ToolCall,
LLMMapper and LLMRepairPlanner. Read contracts and validation before provider calls.

### 6. Data flow
Packaged report + scene records -> explicit links -> UI selection -> inspector.
Live request -> extracted intent -> validated tool plan -> bounded deterministic evidence -> cited report
-> separate authorized human review. Model text never becomes an approval identity.

### 7. Concepts first
JSON versus schema validation; provenance; tool orchestration; bounded retries; evidence grounding;
callbacks/session state; local tests versus live provider, database and hosted acceptance.

### 8. Four safe exercises
1. Trace one drift finding to its visible record and explain why an out-of-variant ID is excluded.
2. Remove a node's record in a copied test and verify it loses its selectable link.
3. Read the failed live assertion and distinguish absent evidence from a compatibility failure.
4. Run mocked investigation tests and explain why passing mocks cannot establish local-model success.
These are proposed exercises, not claims of completed user work. Do not use private data or credentials.

### 9. Interview questions and answers
- **Beginner: Is this public panel a chatbot?** No; it presents hashed offline examples with explicit labels.
- **Intermediate: Why does valid JSON not prove valid planning?** Pydantic also checks tool names,
  arguments and cross-field invariants required by the executor.
- **Architecture: Who decides compatibility?** Deterministic engineering rules, not graph reachability or
  a model's prose. Human acceptance of a recommendation still does not authorize publication.
- **Debugging: What caused this live failure?** No evidence was retrieved. Separate extraction passed,
  separate planning failed validation. The exact rejected field/model cause is unproven without raw
  rejected structured output; do not overstate diagnosis.
- **Trade-off: Why link findings instead of recommendations?** The existing projection explicitly maps
  findings to records but has no per-recommendation association.
- **Testing: What passed?** 190 selected local regressions and 78 assistant/public/comparison tests;
  the actual live smoke failed. No new hosted/browser/database acceptance is implied.

### 10. Explain independently
Draw both paths, explain structured validation and provenance, show where model execution stops and
human authorization begins, and honestly distinguish implemented UI, mocked verification, failed live
acceptance and remaining work. Development is AI-assisted; no independent authorship/mastery is claimed.


## Phase 5 continuation learning summary — 2026-12-01

### 1. What we built
Explicit planner/extraction contract guidance, shared bounded LLM settings, a safe opt-in planner diagnostic,
new actual-provider acceptance cases and strict regressions. Live outcomes are recorded separately;
writing this explanation does not mark Phase 5 complete.

### 2. Why
The model reproduced a dataset verify call carrying a component ID. Pydantic correctly rejected it,
but the old diagnostic hid the location. Mapping/repair also ignored investigation's configured limits,
so their actual CPU-local requests timed out with fixed 45-second SDK settings and a retry.

### 3. How it works step by step
A generated synthetic request becomes extracted targets/needs. Planning sees that intent, existing
evidence, attempts/outcomes and remaining bounds. Pydantic validates both fields and combinations.
Only valid calls run deterministic tools. Their evidence IDs/provenance feed report construction.
Synthesis chooses citations, which Python checks independently. Human authorization stays separate.

### 4. Files to study
app/investigation.py; app/llm_config.py; app/agents.py; app/resolution.py;
scripts/diagnose_investigation_planner.py; tests/unit/test_investigation_llm.py;
tests/unit/test_llm_config.py; tests/unit/test_investigation_diagnostics.py;
tests/live/conftest.py; tests/live/test_phase5_acceptance.py; tests/live/test_investigation_live.py.

### 5. Important functions and classes
ToolCall.arguments, Decision, InvestigationState, LLMInvestigator.extract/decide/_structured,
execution_settings, mapping_graph, LLMRepairPlanner.propose, resolution.propose,
response_structure and validation_details. Read their contracts before studying model responses.

### 6. Data flow
LangGraph nodes return dictionary updates. The workflow explicitly appends plan/evidence history;
there is no automatic list append in the state declaration. Intake -> planning -> tool -> review repeats
within bounds, then finalize -> synthesis. Invalid plans go to a partial report without running the call.
Model text never becomes an approval identity, database mutation or engineering permission.

### 7. Prerequisites
Python dictionaries/lists, JSON, Pydantic field versus cross-field validation, JSON schema limitations,
state-machine routing, HTTP timeouts/retries, immutable copies, evidence provenance and authorization.
Valid JSON does not imply a valid tool call; a typed call does not imply engineering compatibility.

### 8. Five safe exercises
1. Replay the recorded verify-plus-entity object in a unit test and inspect location calls[0].
2. Compare ToolCall.model_json_schema() with ToolCall.arguments; identify the missing cross-field rule.
3. Trace one evidence ID through the live smoke's recorded call and citation, without using private data.
4. Set an out-of-range timeout in a monkeypatched test and verify rejection before any network call.
5. Use the diagnostic sanitizer on a fake extra key and free text; confirm neither appears in its output.
These are proposed exercises, not claims of user completion or independent authorship.

### 9. Interview questions and accurate answers
- **What was the rejected field?** A real reproduction returned entity_id=F0000-brake on verify inside
  calls[0]. The dataset-tool validator rejected that argument combination. The original raw response
  was not retained, so do not claim it was recovered.
- **Was JSON parsing broken?** The reproduced object could be parsed, but violated a Python semantic
  invariant absent from generated JSON schema. Prompt guidance needed to state that invariant.
- **Why not silently remove entity_id?** That would disguise an invalid model action. Keep rejection and
  make the prompt explain the existing contract.
- **How does LangGraph share evidence?** Nodes return named state updates; this implementation explicitly
  copies/appends evidence and attempts, then routes based on pending calls and limits.
- **Why did mapping/repair time out despite timeout=120 configuration?** Their wrappers hardcoded 45 seconds
  and one SDK retry. Shared execution_settings now validates and applies the same bounded settings.
- **Does ACCEPT or validated reasoning authorize an engineering change?** No. Recommendation review,
  deterministic engineering validation and authenticated promotion are separate gates.
- **What does a live failure prove?** Only its observed outcome under recorded settings. A timeout is not
  proof of an invalid schema or permanent model incapability, and passing one synthetic case is not
  proof of all records, models, production or hosted authentication.

### 10. Explain without Codex
Draw the state/evidence flow, reproduce the exact validator rejection, explain the smallest prompt/config
corrections, distinguish model-generated proposals from deterministic facts and authorization, and read
the recorded successes/failures without overstating coverage. This remains AI-assisted development.


### Phase 5 additional interview lesson: configuration versus wire behavior

**Why can a configured token cap fail to reach a provider?** The installed LangChain client rewrites
max_tokens to max_completion_tokens, while the matching Ollama 0.40.18 source accepts max_tokens.
An explicit compatible-provider setting now supplies the same bounded cap in the final request body.
The SDK wire test verifies the serialized payload without a network call. This is a mocked transport
regression, not live inference. Live truncation testing is separately recorded.

**Exercise:** compare execution_settings(), ChatOpenAI's payload and the MockTransport-captured body.
Explain why a constructor-argument assertion alone cannot establish server-side enforcement. Do not
print headers, credentials or private engineering data. This is a proposed exercise, not completed work.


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


## Phase 5 finalization study handover — 2026-12-02

### 1. Complete investigation workflow
Start with the generated synthetic baseline and a request. app/investigation.py builds an
EngineeringTools snapshot and runs intake -> planning -> tool -> review, then finalize -> synthesis.
The successful live report and exact evidence path are saved in the closure evidence, not represented
as mocked or archived execution. Public examples remain explicitly precomputed.

### 2. Extraction and planning
LLMInvestigator.extract returns identifiers and requested needs. decide sees those needs, existing
evidence, prior attempts, unavailable entities and remaining bounds. The correction explains that
missing verification requires verify even without an entity ID; a component read is not verification.
Existing findings are inconsistencies to report, not permission to call the configuration compatible.

### 3. Tool calls and Pydantic
JSON is a format, not proof of a valid action. ToolCall checks fields, enums and bounds and rejects
invalid combinations: verify with entity_id is forbidden. Extra fields cannot smuggle an approval.
Decision must explicitly contain calls. Model output never executes Python code.

### 4. Evidence and provenance
EngineeringTools invokes existing read-only record, dependency, twin and verification functions.
Results receive evidence IDs and classifications. Provenance paths identify their source. A failed
lookup or provider request remains missing/unavailable evidence; it is not a successful engineering fact.

### 5. LangGraph state
InvestigationState is a dictionary of named values. Nodes return updates; list histories are explicitly
copied/appended by this implementation. Routing depends on pending calls, outcomes and bounds, rather
than trusting an LLM statement that work was completed. Do not confuse a valid empty plan with task success.

### 6. Mapping and restoration
app/agents.py runs profile -> propose -> validate -> retry or human review. The deterministic versioned
mapper remains available by explicit selection. app/resolution.py performs a direct provider call;
it is not its own LangGraph graph. Restoration uses authoritative source-field values in a detached
candidate, then existing service validation and human-decision gates. A live timeout is not proof of
wrong mapping values: no response reached validation.

### 7. Grounded synthesis
The model chooses citations. Python checks evidence IDs, pointers and categories and renders exact
cited facts. Connectivity is potential exposure, not incompatibility. No evidence means no grounded
reasoning claim. Hidden provider reasoning is not collected or displayed.

### 8. Failures and bounded retries
app/llm_config.py validates SDK timeouts, retries and token caps. Ollama's max_tokens wire option is
explicit; other providers retain their defaults. SDK retries and graph attempts are separate budgets.
This release stops tuning after at most two corrected attempts per remaining capability. Keep failures
and timings, never replace them with fabricated fallback success.

### 9. Deterministic authority
verify() checks the existing engineering rules. The core live test independently verifies its baseline
and labels that test-harness step honestly; the lookup agent did not invoke verify. The separate
dataset-plan test did invoke the actual verify tool. Neither demonstrates physical vehicle safety.

### 10. Human boundaries
Reports require human review. resolution.propose leaves blocked design choices unchanged;
MigrationService.decide_repair rejects approval of blocked proposals. Authenticated review and promotion
remain separate server-side gates, including fresh validation and staging/publication integrity. AI
recommendation acceptance is not permission to publish an engineering change.

### Study order and exercises
Study dictionaries/JSON, Pydantic field and cross-field checks, state routing, HTTP budgets, evidence
citations, then authorization. Read app/investigation.py, app/agents.py, app/resolution.py,
app/llm_config.py, tests/live/test_investigation_live.py and tests/live/test_phase5_acceptance.py.

1. Reproduce the invalid verify/entity_id combination in a unit test and explain why it is rejected.
2. Trace the closure report's evidence ID from tool result to rendered citation.
3. Compare the missing-verification plan with the earlier empty-plan failure; explain the prompt correction.
4. Run the deterministic mapping/source-restoration tests without a provider and explain their limits.
5. Read the recorded blocked-plan replay test and explain why an approve request still fails.

These are suggested synthetic-data exercises, not completed user work or independent authorship claims.

### Interview questions
- **Why not equate valid JSON with success?** Typed, semantically valid calls can still fail to retrieve
  requested evidence; the acceptance test checks actual actions, results and grounding.
- **Why not increase timeouts indefinitely?** That hides an unreliable release capability and exhausts
  execution budgets. Record the model/configuration limit and retain explicit deterministic modes.
- **What caused the restoration bottleneck?** Earlier failures occurred inside the provider request,
  before source application; it is not a LangGraph restoration loop or database retrieval delay.
  Exact server-side generation/queue contributions were not measured.
- **Who authorizes change?** Authenticated humans through existing backend gates; neither confidence,
  graph connectivity, a passed simulation nor an AI recommendation grants that authority.
- **What should you explain independently?** Draw request -> typed plan -> deterministic evidence ->
  checked citation -> report -> separate human review, and distinguish local, live, historical and
  hosted-unverified results. Development is AI-assisted.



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

Questions and answers:
- Beginner: Is exp a duration? No, it is an absolute epoch timestamp; exp minus iat is the duration.
- Intermediate: Why can a numeric string fail? PyJWT can coerce it, but this application still requires int.
- Architecture: Does a verified signature guarantee approval? No, claims/time and current reviewer grants follow.
- Debugging: Does invalid_timestamps prove clock drift? No, it also includes type and lifetime failures.
- Trade-off: Why a generic fallback? Unrecognized library errors must not fabricate a field diagnosis or leak text.
Practice drawing the three timestamps, running a boundary test, adding a synthetic type case and explaining
first-failure precedence. Study _rejection_reason/_validate and frozen-clock tests; learn epochs and
exceptions first. Explain the bearer→verification→time→grant flow independently. The full10-part learning
summary is in DEVELOPMENT_LOG.md. Hosted acceptance and owner-completed learning exercises remain unverified.
