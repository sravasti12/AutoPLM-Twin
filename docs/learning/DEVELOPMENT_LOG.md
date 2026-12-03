# Development and learning log

This is an append-only learning history initialized on 2026-11-29. It does not reconstruct undocumented
past work or replace [PROJECT_PROGRESS.md](../../PROJECT_PROGRESS.md). Preserve prior entries; add dated
corrections if an earlier statement becomes inaccurate. Status applies at the date/source stated.

## Evidence baseline imported at setup

- Source: main at c191032; uncommitted project-guide/PDF/architecture and Phase 0 audit documentation exist.
- Historical 2026-11-14 release evidence: 735 passed, one live-provider test skipped, including 12 real local
  MongoDB integration cases; full-source Ruff/Mypy/pip checks and remote CI were recorded as passing.
- These totals were not rerun to establish the learning directory. They do not prove current hosted login,
  new WebGL functionality, actual live LLM quality or independent user authorship.
- Earlier implementation/incident/acceptance records remain in PROJECT_PROGRESS.md and
  [DEMONSTRATION_STATUS.md](../DEMONSTRATION_STATUS.md); no historical audit or actor record is edited.

## 2026-11-29 — Phase 0: 3D completion mission audit

**Objective:** identify why public rendering is tables-first and propose a safe Three.js extension, without
starting Phase 1. This entry imports the actual audit evidence from [PHASE0_3D_AUDIT.md](../PHASE0_3D_AUDIT.md).

- **Necessary because:** the mandatory 3D release requirement is not met by the existing private SVG feature.
- **Implemented:** documentation audit/proposal only. Public workspace uses JSON/evidence tabs; 2D vehicle
  is reviewer-only. The HTML component has selection messages but no Three.js/WebGL engine.
- **Files:** docs/PHASE0_3D_AUDIT.md; synchronized README.md and PROJECT_PROGRESS.md changes. Earlier
  uncommitted PDF/module-guide work was preserved, not claimed as newly implemented source.
- **Interfaces studied:** render_public_workspace, render_vehicle, vehicle_view/vehicle_svg, build_twin,
  compare_twins, assess, verify, reverse_dependencies and simulate.
- **Dependencies:** none added/changed. Version-pinned local Three.js/addon assets are proposed only.
- **Actual command:**

```powershell
python -m pytest tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_dependencies.py tests/unit/test_mechanical.py tests/unit/test_what_if.py tests/unit/test_engineering.py tests/unit/test_migration.py -q --tb=short --basetemp=artifacts/phase0-3d-audit -p no:cacheprovider
```

- **Result:** 213 passed in 32.12s. Relevant existing behavior was checked; no new WebGL browser, live LLM,
  current hosted Auth0, remote CI or real database acceptance was performed in that audit.
- **Bug/gap identified:** missing public renderer integration and absent 3D assets, not simply a stale
  deployment. No application bug was fixed during the audit; the proposed implementation remains gated.
- **Decisions:** reuse Python domain results and Streamlit component messaging; recommend Three.js and
  procedural non-OEM geometry; preserve 2D fallback, snapshots, fingerprints and authorization.
- **Limitations:** public projections lack full scene data; mechanical public fixture needed; trace events
  do not contain measured packet routes; unknown/cyclic/truncated graph results cannot become compatibility.
- **Learning summary:** recorded in INTERVIEW_PREPARATION.md under Phase 0. Phase 1 awaits approval.

## 2026-11-29 — Learning documentation setup

**Objective:** establish durable explanations and phase-by-phase learning records before 3D development.

- **Necessary because:** code completion does not by itself establish the owner's understanding or ability
  to explain design, debugging and verification in interviews.
- **Implemented:** five linked learning documents, repository maintenance guidance, source/test references,
  beginner concepts, actual versus proposed diagrams, observed/proposed decision records, practical interview
  questions, initial study roadmap, Phase 0 learning summary and future entry/handover templates.
- **Files created:** docs/learning/PROJECT_LEARNING_GUIDE.md, ARCHITECTURE_DEEP_DIVE.md,
  DEVELOPMENT_LOG.md, TECHNICAL_DECISIONS.md and INTERVIEW_PREPARATION.md; root AGENTS.md.
- **Files updated:** README.md and PROJECT_PROGRESS.md. Existing uncommitted documents are preserved.
- **Important interfaces:** no function/class was implemented. Documentation names only inspected existing
  interfaces; proposed 3D paths remain marked planned.
- **Dependencies:** none added/changed. No application code, tests, settings, database permissions or secret
  files changed. No deployment, commit, push or release/tag.
- **Commands executed:** focused Get-Content/rg source/document inspection, git status/diff checks and an
  offline documentation validator (links, source symbols, module/test paths, headings and Mermaid fences).
- **Actual results:** offline validator passed for five documents, ten local links, 38 existing source paths,
  31 existing test filenames and 40 existing source symbols. Verified 30 interview questions, ten decision
  records, five Mermaid blocks and all ten Phase 0 summary sections; Markdown fences balance. This checks
  documentation references/structure, not new application or Mermaid-renderer behavior. git diff --check
  passed with an informational pre-existing LF/CRLF warning. No unit/integration/provider suite was rerun;
  historical results above retain their original dates.
- **Bugs/fixes:** no application bug fixed. The documentation prevents an inaccurate claim that Three.js
  or a hosted reviewer workflow has already been implemented and verified.
- **Decisions:** explanation-first documents, append-only development entries, status-tagged decisions,
  source-grounded answers and explicit AI-assisted authorship. Repository AGENTS.md reminds future phases
  to maintain all five documents alongside README/progress and provide a learning summary.
- **Limitations:** examples/exercises are not claims of user completion. Future source changes require real
  maintenance; a checklist does not automatically certify accuracy. Final learning handover remains future.
- **Next step:** review this learning baseline and obtain explicit approval before Phase 1.

## Mandatory checklist after every approved phase

1. Confirm the authorized scope and preserve unrelated work/history.
2. Record changes, why, exact paths/interfaces, dependency changes and important failures/fixes.
3. Update the beginner guide and affected deep-dive sections/diagrams to match real communication.
4. Add decision records; mark proposed versus implemented, and identify retrospective reasoning.
5. Add source-grounded beginner/intermediate/architecture/debugging/trade-off questions with answers.
6. Record exact commands, counts, elapsed times and warnings only from actual runs. Separate mocked,
   real database, live model, browser, hosted and remote CI evidence. A skipped test did not pass.
7. Provide and preserve the ten-part learning summary, including 3–5 safe practical exercises.
8. Update README.md and PROJECT_PROGRESS.md consistently; record limitations, remaining work and Git status.
9. Check links/code references and request the next phase's approval when the user requires it.

## Append template for future phases

Copy this structure into a new dated section. It is a template, not a completed phase record.

```text
Date / phase / source checkpoint:
Objective and acceptance criteria:
Implementation status (implemented / mock-tested / planned / external gate):
What changed and why:
Exact files created/modified:
Important classes/functions and data flow:
Dependencies added/changed (or none):
Commands executed:
Actual results, times and warnings by evidence category:
Bugs encountered and reproduced:
Fixes and why they work:
Technical decision record IDs:
Learning summary and 3–5 exercises:
Known limitations, corrections to earlier entries and next step:
Commit/push/deployment/tag status and next approval gate:
```

At final handover add the completed source-specific study roadmap, release evidence matrix and honest
remaining gates. Never delete historical failed experiments merely because the final implementation passes.


## 2026-11-29 — Approved completion mission Phase 1: Interactive 3D Digital Twin Explorer

This is Phase 1 of the new 3D completion mission, not a restart of the historical domain-model Phase 1.
User approval was received after the Phase 0 audit and learning-documentation setup. Only this phase was
implemented. Historical pre-approval/no-renderer statements remain true at their earlier checkpoint and
are superseded by this dated entry. Prior uncommitted guides/PDF/architecture/AGENTS.md are preserved.

### Implemented and why

- Public, actual browser WebGL vehicle integrated before existing recorded-evidence tabs, with local pinned
  Three.js 0.181.2/MIT OrbitControls, procedural generic body/chassis/wheels/interior and record markers.
- Orbit/zoom/pan/reset and five presets; search/hover/raycast/list/Python inspector selection; body
  visibility/opacity; electronics/mechanical/dependency layers; adjustable explosion; expanded/mobile layout.
- Typed synthetic visual-input contract and manifest; both existing target-record provenance hashes are
  checked without rewriting the original samples. 13 baseline records; selected variant scene has 11
  actual members and 33 explicit/derived existing dependency edges. No private DB/API/provider call.
- Typed SceneNode/VehicleScene adapter reuses vehicle_view/verify/build_dependency_graph and unchanged
  fingerprint semantics. Actual findings drive statuses. Missing data is unavailable, decorative geometry
  is unselectable and graph connectivity/green status is never approval or a physical-fit conclusion.
- Existing SVG-only component path retained, including click/Enter/Space; initial WebGL/asset failure
  produces selectable SVG. Render-on-event, capped pixel ratio and disposal bound small-scene work.
- Public inspector exposes available record ID/name/kind/revision/version/supplier/lifecycle, actual
  relationships, applicability/configuration and findings. Missing fields are explicit. Current samples
  contain no typed mechanical parts: empty mechanical layer rather than fabricated wheel/suspension data.

### Exact Phase 1 files created or modified

- app/demo_scenarios.py; app/public_data/vehicle_baseline_v1.json; app/public_data/vehicle_manifest_v1.json.
- dashboard/public_workspace.py; dashboard/vehicle_3d_workspace.py; dashboard/vehicle_scene.py.
- dashboard/vehicle_component/index.html; vehicle_bridge.js; vehicle3d.js; vehicle3d.css; ASSETS.md.
- dashboard/vehicle_component/vendor/three.module.js; three.core.js; OrbitControls.js; LICENSE.txt; versions.json.
- pyproject.toml; scripts/build_public_samples.py; tests/unit/test_vehicle.py; tests/unit/test_vehicle_scene.py;
  tests/browser/test_vehicle_3d.py.
- README.md; PROJECT_PROGRESS.md; all five docs/learning/*.md files; docs/images/phase1-vehicle-3d.png;
  docs/images/phase1-vehicle-3d-mobile.png.

Prior unrelated documentation files remain uncommitted; they were not recreated or deleted in this phase.
Ignored artifacts hold test logs/browser profiles/build wheel/helpers/screenshots; these are local evidence,
not source/configuration or a release. No engineering, authentication, authorization, persistence or LLM
module changed. No Python dependencies/lock versions changed; frontend vendor files are newly pinned.

### Important interfaces and decisions

load_vehicle_baseline -> build_vehicle_scene -> render_public_vehicle -> component bridge ->
createVehicleRenderer/update/present/hit -> `{id,event}` -> validated Python session/inspector.
See TD-11 (implements TD-09 proposal), TD-12 (separate synthetic visual inputs) and TD-13 (presentation
versus domain authority) in docs/learning/TECHNICAL_DECISIONS.md. The deep dive contains updated diagrams.

### Actual verification and commands

1. `python -m pytest tests/unit/test_vehicle_scene.py tests/unit/test_vehicle.py tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_reviewer_login.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_promotion_authorization.py tests/unit/test_security_boundaries.py -q --tb=short --basetemp=artifacts/phase1-final-regressions -p no:cacheprovider`
   **289 passed in 18.44s**, with 117 existing mongomock utcnow deprecation warnings.
2. `python -m pytest tests/unit/test_what_if.py -q --tb=short --basetemp=artifacts/phase1-what-if -p no:cacheprovider`
   **14 passed in 0.20s**. These plus the selected regressions total 303 distinct unit/dashboard/security cases.
3. `$env:AUTOPLM_BROWSER_TESTS='1'; python -m pytest tests/browser/test_vehicle_3d.py -q --tb=short --basetemp=artifacts/phase1-browser-touch -p no:cacheprovider`
   **5 passed in 3.99s** in isolated headless Windows Edge with actual WebGL. Tests cover camera presets,
   native orbit/right-pan/wheel, mesh hover/raycast click, selection synchronization, visibility/opacity,
   explosion/edges, 390px responsive layout, emulated touch orbit, actual failure status, unavailable WebGL,
   blocked local asset and SVG Enter/Space/legacy payload compatibility. No runtime CDN requests.
4. `python -m ruff check app dashboard tests scripts`: passed.
   `python -m mypy --explicit-package-bases app dashboard scripts`: passed, **42 source files**.
   `python -m pip check`: no broken requirements.
5. `python -m pip wheel . --no-deps --wheel-dir artifacts/phase1-dist`: passed after permitted network
   access to the declared setuptools build requirement; initial sandbox attempt failed with WinError 10013.
   Installed the wheel with `pip install --no-deps --force-reinstall` into the existing isolated artifact
   environment. From outside checkout, `python -I` verified site-packages imports, fixed synthetic inputs,
   scene, CSS/HTML and all vendor hashes. Actual installed Streamlit public page/iframe and selection rerun
   passed in an isolated browser with backend deliberately unavailable. A helper's initial document.body
   loading race was fixed with an optional-chain readiness condition; no application change was needed.
6. Local isolated smoke: 11 record nodes, 1,380 rendered triangles, measured first render **164.6ms**.
   This is one local headless run, not a general performance/FPS benchmark. Screenshots are synthetic only.
   Browser/unit/package results do not imply deployed Cloud/Auth0/mobile-device acceptance.

### Bugs encountered and fixes

- Moving legacy event code to the bridge broke a source-inspection test and Windows default decoding;
  it now inspects HTML plus external bridge explicitly as UTF-8 while preserving the same protocol asserts.
- A new status test initially expected an unaffected variant; actual deterministic finding provenance also
  affected it, so the expectation was corrected to the real verifier result rather than weakening the engine.
- Mobile test harness lacked a viewport meta tag; corrected the harness so 390px emulation is meaningful.
- Selection suppression initially compared the last emitted ID. Selecting A -> Python B -> A could be
  ignored; compare against current renderer selection instead, with a focused real-browser regression.
- A browser-helper deprecated connection pattern was changed to context-managed websockets. Ruff line
  lengths were corrected. No domain behavior was altered to make tests pass.

### Limitations, remaining work and approval gate

- This is a small illustrative one-fleet configuration, not CAD/validated dynamics/physical fit/live telemetry.
  Body/wheels are decorative; floating context nodes are not physical installations. No new mechanical dataset.
- Actual Windows Edge rendering and emulated touch passed; Safari/Firefox and physical mobile devices are
  unverified. Initial failures fall back to SVG; mid-session WebGL context loss currently instructs reload.
- No fresh MongoDB/live-provider run: persistence/provider logic was unchanged. Existing reviewer/security
  regressions passed, but this phase does not claim current hosted Auth0 acceptance or a new remote CI run.
- Source/target 3D comparison, public what-if editing, scenario expansion, simulation playback, AI panel,
  final portfolio polish, hosted 3D and release gates remain later phases. Existing engines were not rebuilt.
- Next recommended task, only after user approval: completion mission Phase 2, original/proposed twin
  comparison and overlays, reusing the existing twin/what-if contracts. No new phase has started.
- No deployment, commit, push or tag. Original historical audit/identity evidence is untouched.

### Learning summary


See also the persistent Phase 1 interview/learning summary.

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


### Phase 1 final verification addendum — 2026-11-29

- Repeated the same five browser acceptance cases against the installed wheel from outside the checkout
  using `python -I -m pytest test_installed_vehicle_3d.py -q --tb=short --basetemp=pytest-installed -p no:cacheprovider`
  with browser opt-in and its marker registered: **5 passed in 3.90s**. These are the same five cases, not
  five additional distinct tests. Source-tree browser result remains 5 passed in 3.99s.
- Final `python -m ruff check app dashboard tests scripts` passed;
  `python -m mypy --explicit-package-bases app dashboard scripts` passed (42 source files).
- `git diff --check` passed with informational LF/CRLF normalization warnings. Offline documentation
  validation passed: five learning files, 43 local links and balanced Markdown fences; both original public
  artifact hashes unchanged. This is reference/structure validation, not a Mermaid renderer acceptance claim.
- Visually inspected desktop, 390px mobile-emulation and installed Streamlit screenshots. Removed only
  the newly generated, workspace-verified build directory; original uncommitted work remains preserved.
- No new phase, deployment, commit, push or tag was started. Phase 2 requires explicit approval.


## 2026-11-29 — Approved completion mission Phase 2: Source and Target 3D Comparison

User approval followed the Phase 1 completion report. Starting checkpoint: clean main at 6547a86
(`feat: add interactive 3D digital twin explorer`). This phase does not restart historical migration Phase 2.
Earlier Phase 0/1 entries remain historical. No Phase 3 editing/scenario expansion/playback/AI work started.

### Implementation and engineering decisions

- Added load_vehicle_pair with source provenance verification; reused both existing synthetic baseline
  artifacts and catalog entries unchanged. No new public dataset, arbitrary lookup or MongoDB fallback.
- Added typed VehicleComparison/ComponentComparison and build_vehicle_comparison: detached Dataset
  validation, unique identities, <=128 records per side; actual build_twin/compare_twins for displayed
  fingerprints/differences; existing pure assess for direct-change dependency paths/provenance and bounds.
  The deterministic internal proposal is adapter input only: never persisted, applied or authorized.
- Added source/target/overlay/paired UI modes, exact before/after records/paths, side-specific findings,
  membership and exposure inspection. Existing mechanical/BOM structures are supported and tested via
  the established mechanical fixture; public examples remain only equivalent and revision drift.
- Added backward-compatible scene change/membership/evidence fields and a separate presentation view_id.
  Twin SHA-256 contracts are untouched. Removed/added variant members retain selectable ghost markers
  even when their global records still exist. Unknown data never becomes an invented engineering verdict.
- Extended the existing iframe to at most two scoped reusable renderers, unique target-* IDs and scoped
  CSS, local optional camera sync/unlink/relink and shared selection. <=1000px stacks both scenes.
  Camera movement stays local; it does not invoke Python, FastAPI or an execution endpoint.
- Change/exposure outlines supplement rather than replace Python verification fill. Incompatibility and
  missing dependencies come from actual findings; graph exposure remains potential only. Truncation is visible.
- Preserved single-view controls, legacy SVG, initial module/WebGL fallback, resource disposal, pixel-ratio
  cap, public/private boundaries and all migration/reviewer safeguards. No engineering/auth/API/DB engine changed.
- Decisions: TD-14 (reuse pure assessment) and TD-15 (scoped renderers/local sync/separate visual channels).

### Exact files created and modified in Phase 2

- app/demo_scenarios.py — packaged source/target pair loader and source provenance check.
- dashboard/vehicle_comparison.py (new) — typed read-only comparison adapter and evidence mapping.
- dashboard/vehicle_scene.py — backward-compatible change/membership/evidence/presentation-key fields.
- dashboard/vehicle_3d_workspace.py — view modes, paired payload and evidence inspector.
- dashboard/vehicle_component/index.html — comparison controls/grid/change legend.
- dashboard/vehicle_component/vehicle_bridge.js — two scoped renderers, shared selection, local sync and fallback.
- dashboard/vehicle_component/vehicle3d.js — scoped controls, change outlines/ghosts and guarded camera API.
- dashboard/vehicle_component/vehicle3d.css — both-root styles and responsive comparison layout.
- tests/unit/test_vehicle_comparison.py (new) — 12 focused cases including parametrized variants.
- tests/browser/test_vehicle_3d.py — one new paired acceptance case plus preserved five Phase 1 cases.
- README.md; PROJECT_PROGRESS.md; docs/learning/PROJECT_LEARNING_GUIDE.md;
  docs/learning/ARCHITECTURE_DEEP_DIVE.md; docs/learning/DEVELOPMENT_LOG.md;
  docs/learning/TECHNICAL_DECISIONS.md; docs/learning/INTERVIEW_PREPARATION.md.
- docs/images/phase2-source-target.png; docs/images/phase2-source-target-mobile.png (new synthetic screenshots).

No lock/dependency/vendor versions, original public JSON/hashes, production settings, audit history or
permissions changed. The existing package discovery/asset globs cover the new module/updated assets.
Ignored artifacts contain build/test/browser helpers and evidence only; no credentials were included.

### Actual tests, commands and results

Executed using the existing .venv Python; commands below abbreviate that interpreter as python.

1. `python -m pytest tests/unit/test_vehicle_comparison.py tests/unit/test_vehicle_scene.py tests/unit/test_vehicle.py tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_reviewer_login.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_what_if.py tests/unit/test_promotion_authorization.py tests/unit/test_security_boundaries.py -q --tb=short --basetemp=artifacts/phase2-final-regressions -p no:cacheprovider`
   **313 passed in 24.13s**, with 117 pre-existing mongomock utcnow deprecation warnings.
2. After adding source-provenance mismatch and traversal-truncation coverage:
   `python -m pytest tests/unit/test_vehicle_comparison.py tests/unit/test_vehicle_scene.py -q --tb=short --basetemp=artifacts/phase2-final-focused -p no:cacheprovider`
   **22 passed in 5.57s**. Includes 12 comparison cases and 10 scene cases; overlaps the first run, so do not sum counts.
3. `$env:AUTOPLM_BROWSER_TESTS='1'; python -m pytest tests/browser/test_vehicle_3d.py -q --tb=short --basetemp=artifacts/phase2-browser-style-fixed -p no:cacheprovider`
   **6 passed in 5.51s**, actual isolated Windows Edge/WebGL. The new case exercises paired source/target
   rendering, camera sync/independence/relink, shared selection, Python-derived different statuses, unique
   DOM IDs, actual second-view CSS dimensions/list bounds, mode reuse and 390px stacked layout. Five
   earlier cases preserve camera gestures/raycast/touch/selection/layers and WebGL/asset/SVG fallback.
4. `python -m ruff check app dashboard tests scripts`: passed.
   `python -m mypy --explicit-package-bases app dashboard scripts`: passed, **43 source files**.
   `python -m pip check`: no broken requirements.
5. `python -m pip wheel . --no-deps --wheel-dir artifacts/phase2-dist`: passed, no version/dependency change.
   Wheel installed with `pip install --no-deps --force-reinstall` into the existing isolated artifact venv.
   From outside checkout, `python -I -m pytest test_installed_vehicle_3d.py -q --tb=short --basetemp=pytest-installed -p no:cacheprovider`
   with the browser marker registered: **6 passed in 7.17s**. These are the same six cases, not six additional cases.
   Installed source/target adapter, modules and local assets load from site-packages. Separate real installed
   Streamlit smoke evidence is recorded in the final addendum below.

### Bugs encountered and resolved

- Initial camera relink passed diagnostic `{camera,target}` where applyCamera expected `{position,target}`.
  Explicit mapping fixes relink and initial synchronization; the test reproduces unlink/preset/relink.
- Initial secondary initialization could emit a default camera before its renderer was assigned; the callback
  now waits for the secondary instance, preserving the existing camera. Mirrored preset labels stay aligned.
- Although both scenes rendered triangles, screenshot inspection found target-* IDs missed source-only CSS.
  Scoped both-root selectors fixed oversized/clipped target content; real-browser layout assertions now catch it.
- Initial Ruff line lengths and Mypy local inference/ChangeState typing were corrected. No engine rules,
  expected domain findings or fingerprint contract were weakened to pass tests.

### Limitations, verification boundaries and next gate

Public read-only synthetic comparison only; no new private-job viewer/API, scenario editor, eight-scenario
catalog, persisted proposal, simulation playback or AI panel. Mechanical/BOM support is fixture-tested but
not added as a published sample. Geometry remains illustrative, not CAD, fit, telemetry or vehicle dynamics.
Existing traversal bounds may limit exposure; this is explicit. Some BOM differences are list-valued because
that is the existing comparator contract. <=128 record inputs are a deliberate small-demo bound.

Windows Edge/WebGL, mocked-service/AppTest and local installed-package evidence are distinct from hosted,
Safari/Firefox, physical-device, live-model or current real-MongoDB acceptance. No persistence/auth/provider
logic changed, so no new MongoDB/live-provider run was performed or claimed. Mid-session context loss
continues to instruct reload; seamless GPU-loss recovery is not claimed.

No deployment, commit, push, tag or historical audit alteration. Next recommended scope, **only after approval**:
completion mission Phase 3 public isolated what-if scenarios, reusing existing contracts and selecting only
supported bounded synthetic cases. Do not infer permission to begin it from this Phase 2 approval.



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


### Phase 2 final verification addendum — 2026-11-29

- Clarified the presentation modes: Source/Migrated target show actual present members and base verification
  fill without change outlines; Difference overlay and paired comparison show change outlines/explicit
  ghosts. This is a UI visibility choice over Python-derived states, not frontend comparison logic.
- Added a second Phase 2 browser case using an adapted existing synthetic fixture only (not a new public
  sample): a removed ECU remains a selectable overlay ghost, is hidden in base target view and is a real
  present member in source view. Earlier six-case results above are historical intermediate results.
- Final source browser command:
  `$env:AUTOPLM_BROWSER_TESTS='1'; python -m pytest tests/browser/test_vehicle_3d.py -q --tb=short --basetemp=artifacts/phase2-browser-ghosts -p no:cacheprovider`
  **7 passed in 4.95s**. Browser file now has five preserved Phase 1 cases and two Phase 2 cases.
- Rebuilt/reinstalled the wheel after the final overlay behavior. Outside checkout, the same seven copied
  cases passed using `python -I -m pytest test_installed_vehicle_3d.py -q --tb=short --basetemp=pytest-installed-ghosts -p no:cacheprovider`
  with opt-in/registered marker: **7 passed in 6.46s**. Do not count source and installed runs as distinct cases.
- Real installed Streamlit smoke **passed**: public page without backend/database/reviewer credentials,
  actual WebGL, canvas selection reflected in the Python selector, and paired-view switching/rendering.
  Each inspected scene had 11 nodes and 1,380 triangles; first source render in this single smoke run was
  54.1ms. This is one local measurement, not a performance/FPS benchmark or hosted acceptance claim.
- Test-helper failures were distinct from application defects: selected values live in input.value rather
  than innerText; old data-baseweb markup assumptions were wrong; native click/dropdown positioning was
  unreliable around the fixed page header. Using the actual input value and accessible keyboard navigation
  completed the smoke without changing application logic. Earlier failed smoke attempts are retained in
  ignored local evidence; none was claimed as a pass.
- Final Ruff on app/dashboard/tests/scripts passed; Mypy passed on all **43 source files**; pip check
  passed. `git diff --check` passed with LF/CRLF informational warnings. Offline validation passed for
  five learning documents, 44 local links, balanced fences and unchanged original public artifact hashes.
  This does not claim a rendered Mermaid-diagram verification.
- Inspected paired desktop and mobile-emulation images; copied only synthetic screenshots. Removed only
  the newly generated, workspace-verified build directory. Starting Git tree was clean; 19 Phase 2 source,
  test/documentation/image files remain changed/untracked. No commit, push, deployment, release or tag.

### Manual Phase 2 usage

1. In the existing environment run `python -m streamlit run dashboard/streamlit_app.py`.
2. Open Public Demonstration; choose the hardware-revision-drift sample and F0000-standard.
3. Select brake. Inspect source/target hardware_revision, the exact twin path, separate findings and exposure.
4. Try Source, Migrated target, Difference overlay and Side-by-side; link/unlink cameras and inspect selection.
5. Narrow the viewport to stack both scenes; inspect equivalent data's no-difference message. Neither view
   nor no-difference status authorizes migration. No live model/database is needed for this public workflow.

Phase 2 local acceptance is complete. Hosted/physical-device/other-browser gates remain unverified. Stop
for explicit approval before Phase 3 isolated what-if scenarios. No scenario editor or catalog expansion
has been implemented.


### 2026-11-30 — Phase 2 resumed handover checkpoint

Resumed the completed local Phase 2 work after the user requested continuation. Preserved all 19 pending
files and prior entries; no Phase 3 work started. The final browser edit retained the original Phase 1
local-only network assertion in its original mobile/layout case as well as the new ghost case.

The focused browser recheck used `AUTOPLM_BROWSER_TESTS=1` and
`python -m pytest tests/browser/test_vehicle_3d.py -q -k body --tb=short --basetemp=artifacts/phase2-browser-network-check -p no:cacheprovider`:
**1 passed, 6 deselected in 2.68s**. This is an existing case rerun, not another distinct test. Final Ruff
and Mypy checks passed (43 source files); the resumed `git diff --check` passed with informational line-ending
warnings. Earlier 313/22/7 and installed Streamlit results retain their recorded commands and scope; no
full-suite, MongoDB, hosted or live-provider rerun is claimed. Local acceptance is complete; request explicit
Phase 3 approval. Nothing was deployed, committed, pushed or tagged.


## 2026-11-30 — Approved completion mission Phase 3: Interactive What-if Engineering Scenarios

Explicit user approval received. Starting source checkpoint: clean main at 3077383 (Phase 2 comparison).
This is completion-mission Phase 3, distinct from earlier historical phase numbering. Earlier records are
preserved. Phase 4 animated playback/live AI and deployment were not authorized or begun.

### Implemented

- Versioned typed eight-case catalog, strict bounded version/revision/BOM controls, detached candidates,
  typed existing-engine proposals/assessment, input-digest stale checks, reset and independent session state.
- Existing two archived sample artifacts/hashes remain unchanged. Added a separate hashed typed bundle:
  exact adaptation of the existing mechanical fixture (17 records) and fixed existing SimPy trace, bound
  to the electronic baseline digest (13 records). No production import from tests or private DB fallback.
- Cases: equivalent, compatible expected update, incompatible revision, missing ECU, missing software
  dependency, mechanical/BOM change, gateway dependency exposure and recorded sensor failure.
- Actual verify/compare/assess outputs drive preview, findings, differences, exposure and provenance.
  Compatible expected-release preview explicitly updates its hypothetical reference; original baseline
  and exact-source migration gates remain unchanged. Preview lists untested row-binding/lock/identity/
  publication gates and cannot approve/promote anything.
- Opt-in Streamlit scenario context preserves default archived comparison and private navigation. Pending
  edits require assessment, reset restores the active baseline, and archived report tabs are labelled separately.
- Recorded runtime final states overlay only matching hardware functions. No configuration finding,
  fingerprint, software failure or physical behavior is fabricated. No public simulation execution, LLM,
  backend request, DB mutation, animation, timeline or autonomous approval was introduced.
- Additional illustrative marker rows avoid mechanical/context overlap; labels explain non-CAD positions
  and recorded runtime fill. Existing renderer and Phase 2 comparison are reused, not rebuilt.

### Exact files created/modified

- app/scenario_explorer.py (new).
- app/public_data/scenario_bundle_v1.json and scenario_manifest_v1.json (new).
- dashboard/scenario_workspace.py (new).
- dashboard/public_workspace.py; dashboard/vehicle_3d_workspace.py; dashboard/vehicle_scene.py.
- dashboard/vehicle_component/index.html; vehicle3d.js; ASSETS.md.
- scripts/build_public_samples.py.
- tests/unit/test_scenario_explorer.py (new); tests/browser/test_vehicle_3d.py.
- README.md; PROJECT_PROGRESS.md; all five docs/learning files (PROJECT_LEARNING_GUIDE.md,
  ARCHITECTURE_DEEP_DIVE.md, DEVELOPMENT_LOG.md, TECHNICAL_DECISIONS.md, INTERVIEW_PREPARATION.md).
- docs/images/phase3-mechanical-scenario.png and phase3-runtime-scenario.png (new synthetic screenshots).

No engineering rule, twin serialization, source reconciliation, API/auth/reviewer, persistence/security
store, MongoDB permissions, dependency lock or vendor-library file changed. Decisions TD-16–18 record
the bounded public boundary, honest expected-reference preview and recorded-runtime choice. Existing
package discovery/JSON globs include the new modules/data without adding dependencies.

### Actual commands and verification

Existing .venv interpreter used; command examples abbreviate it as python.

1. `python -m pytest tests/unit/test_scenario_explorer.py -q --tb=short --basetemp=artifacts/phase3-first -p no:cacheprovider`
   **33 passed in 24.22s**. Includes all eight outcomes, fixture/trace parity, reproducibility, tampering,
   control validation, reset, stale results, immutability, provenance/paths and AppTest all-scenario/edit/reset/session isolation.
2. `python -m pytest tests/unit/test_scenario_explorer.py tests/unit/test_vehicle_comparison.py tests/unit/test_vehicle_scene.py tests/unit/test_vehicle.py tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_reviewer_login.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_what_if.py tests/unit/test_promotion_authorization.py tests/unit/test_security_boundaries.py -q --tb=short --basetemp=artifacts/phase3-regressions -p no:cacheprovider`
   **348 passed in 69.60s**, with 117 pre-existing mongomock utcnow deprecation warnings. The 33 cases are
   included, not additional. Existing legacy fingerprints, source safety and role/private-route checks remain green.
3. `$env:AUTOPLM_BROWSER_TESTS='1'; python -m pytest tests/browser/test_vehicle_3d.py -q --tb=short --basetemp=artifacts/phase3-browser-fixed -p no:cacheprovider`
   **15 passed in 9.13s** in isolated actual Windows Edge/WebGL: seven preserved cases plus eight new
   scenario payload cases, including mechanical layer/selection and recorded runtime status. Screenshots inspected.
4. `python -m ruff check app dashboard tests scripts`: passed. `python -m mypy --explicit-package-bases app dashboard scripts`:
   passed, **45 source files**. `python -m pip check`: no broken requirements.
5. `python -m pip wheel . --no-deps --wheel-dir artifacts/phase3-dist`: built successfully using declared
   build requirements. Final wheel includes new data/modules and local assets. Installed-package and real
   Streamlit acceptance are recorded in the closeout addendum, without guessing pending results.

### Bugs and fixes

- Initial browser run passed seven old cases but eight new readiness checks read parent fixture state as
  an iframe global. Correct parent access plus actual presentation-key readiness fixed the test harness;
  no domain logic was changed to make it pass.
- Strict model/Mypy integration used model_validate for dict-to-Entity conversion and explicit typed UI
  dictionaries/formatters. Ruff corrected long lines/new-file formatting. No new dependency was added.
- Reset retains canvas event deduplication while clearing disposable controls/selection, preventing old
  messages from reapplying stale selection. Pending controls do not silently change displayed results.
- Runtime view hash excludes its own prior value, making repeated presentation overlays idempotent without
  changing the engineering fingerprint. Mechanical/context rows avoid overlapping illustrative positions.

### Limits and next step

Fictional small one-fleet data and bounded controls only; no arbitrary product authoring/private data lookup.
Mechanical records are markers, not CAD/physical-fit/strength models. Runtime is one bounded prerecorded
zero-latency fictional SimPy case, not public live execution, validated physics or telemetry. No event
animation/playback or live AI is implemented in this phase. Deterministic verifier guidance is labelled;
the empty remediation list is not proof of engineering approval.

Record preview is deliberately incomplete; real job source-row, staging, identity, audit/publication gates
remain mandatory. Public scenario calculations do not establish load/stress, hosted Auth0, physical mobile,
Safari/Firefox, real MongoDB or live LLM acceptance. Persistence/providers were unchanged; those services
were not rerun. Current graph traversal bounds and stale-session errors remain explicit.

No deployment, commit, push, tag or historical record change. Stop after Phase 3 handover and request
approval for completion mission Phase 4 animated behavioral simulation driven by actual recorded events.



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


### 2026-12-01 — Phase 3 final acceptance and handover

- Final review found that identical hardware-function names do not justify applying a standard-variant
  trace to a touring variant. Added explicit ScenarioResult.runtime_variant association and a guard:
  the trace applies only to F0000-standard; other variants receive an unassessed warning and no runtime
  overlay. No domain configuration findings, hashes or private authorizations changed.
- Latest focused command:
  `python -m pytest tests/unit/test_scenario_explorer.py -q --tb=short --basetemp=artifacts/phase3-runtime-scope -p no:cacheprovider`
  **34 passed in 16.92s**. Includes the earlier 33 plus the new cross-variant refusal regression. The
  earlier **348 passed** run included the original 33; these overlapping runs must not be summed.
- Final wheel built and installed with no dependency changes into the existing isolated artifact venv.
  Outside the checkout, `python -I -m pytest test_installed_vehicle_3d.py -q --tb=short --basetemp=pytest-installed-final -p no:cacheprovider`
  with the opt-in browser marker registered: **15 passed in 9.87s**. These are the same cases as the
  source **15 passed in 9.13s**, not additional distinct tests. Installed app/dashboard/scenario imports,
  both new JSON resources, manifest/baseline checks and local vendor hashes were verified.
- Real installed Streamlit smoke **passed** without backend/database/reviewer credentials: public WebGL
  selection and paired comparison, scenario selection, R3 mechanical edit/pending state/assessment,
  baseline reset, recorded runtime coloring, and touring-variant unassessed/no-overlay behavior.
- Smoke helper failures were expected asynchronous test issues, not silent passes: reset/reselection
  remounts an iframe and briefly destroys its DevTools context. The helper now guards readiness and
  retries only the specific missing-context transition. Actual JS errors remain failures. No application
  logic was weakened to pass. Prior failed helper attempts remain in ignored local evidence.
- Final Ruff and full scoped Mypy passed (45 source files), pip check reported no broken requirements,
  and git diff --check passed with informational LF/CRLF warnings. Offline documentation validation
  checked five learning files, 45 local links and balanced Markdown fences; original public hashes remain
  unchanged. Mermaid rendering, hosted auth, real MongoDB, live providers and physical devices were not
  freshly tested. A sandbox read restriction on browser-created images required an approved literal-path
  copy; docs were not rewritten/re-appended when the initial copy failed.
- Exact pending inventory: **22 files** listed above (including ASSETS.md and two synthetic screenshots).
  Removed only the newly generated workspace-verified build directory. Existing code/history is preserved;
  no deployment, commit, push, release or tag occurred.

### Manual Phase 3 verification

1. Run `python -m streamlit run dashboard/streamlit_app.py`; open Public Demonstration.
2. Set Engineering view to Isolated what-if scenarios and choose a scenario.
3. For compatible update, compare the original twin delta with the explicitly updated hypothetical
   expected source. The passing record preview still cannot approve or promote a job.
4. For mechanical change, choose R3, assess, inspect the exact part/BOM paths and assembly exposure;
   uncheck BOM alignment to see the existing rule failure. Restore original baseline to remove the proposal.
5. For runtime sensor failure, inspect the labelled recorded trace and overlay; select F0000-touring to
   confirm runtime remains unassessed. No simulation/provider/database operation runs publicly.

Phase 3 local completion and learning documentation are complete. Await explicit approval before Phase 4
animated behavioral simulation. No play/pause/timeline, live AI or cloud deployment work has begun.


## 2026-12-01 — Approved completion mission Phase 4: Animated Behavioral Simulation

Explicit approval received after Phase 3. Starting tree clean at ae3490e (interactive what-if scenarios).
This phase implements recorded behavioral playback only. Phase 5 live LLM verification/deployment was
not started. All earlier learning/history/audit evidence is preserved.

### Implemented and why

- Versioned typed normal/sensor-failure recordings built offline with the existing simulate model; separate
  JSON/manifest, baseline/variant/model association, bounded trace schemas, ordered event/final-state checks.
- PlaybackEvent IDs/source pointers, seven precomputed frames per 28-event recording, exact hardware
  association and conservative observed-read/declared-route evidence. No software state, per-hop execution,
  physical latency, braking dynamics or unobserved signal is invented. Unsupported behavior is unassessed.
- New Behavioral playback public context loads the recording without simulation/backend/DB/provider calls.
  Only its exact F0000-standard variant is selectable. Original snapshots/Phase 3 artifacts remain unchanged.
- Browser-local play/pause/restart/scrub/speed/status/time/history. History Inspect selects actual records
  through the existing allowlisted bridge; same recording reruns retain replay clock/camera. New recording,
  end, leaving playback, hidden page and teardown pause/cancel animation. No idle replay loop when paused.
- Runtime state/route presentation is separate from the configuration payload, findings and SHA-256 twin
  fingerprint. Explicit fault outlines remain visible through decorative geometry. No-event entities are
  runtime-unassessed. SVG selection and Python raw event evidence remain available if 3D cannot load.
- Existing camera/what-if/comparison/review workflows remain intact. No engineering/auth/persistence,
  permission, dependency lock, vendor version or historical audit record changed.

### Exact Phase 4 files created or modified

- app/playback.py (new).
- app/public_data/playback_bundle_v1.json and playback_manifest_v1.json (new).
- dashboard/playback_workspace.py (new).
- dashboard/vehicle_3d_workspace.py; dashboard/scenario_workspace.py (links to new playback view).
- dashboard/vehicle_component/playback.js (new); vehicle3d.js; vehicle_bridge.js; index.html; vehicle3d.css; ASSETS.md.
- scripts/build_public_samples.py.
- tests/unit/test_playback.py (new); tests/browser/test_vehicle_3d.py.
- README.md; PROJECT_PROGRESS.md; all five docs/learning files (PROJECT_LEARNING_GUIDE.md,
  ARCHITECTURE_DEEP_DIVE.md, DEVELOPMENT_LOG.md, TECHNICAL_DECISIONS.md, INTERVIEW_PREPARATION.md).
- docs/images/phase4-normal-playback.png; phase4-sensor-playback.png; phase4-mobile-playback.png (new synthetic images).

Existing package globs include the new modules/JS/JSON; no build framework or dependency added. Ignored
artifacts hold wheels, browser helpers/profiles/logs and local evidence. No credential/URI/token was printed.
Decisions TD-19/20 document precomputed replay and evidence versus illustrative route semantics.

### Actual commands/results

Existing .venv Python used, abbreviated as python below.

1. `python -m pytest tests/unit/test_playback.py -q --tb=short --basetemp=artifacts/phase4-first -p no:cacheprovider`
   **14 passed in 12.52s**. Exact model/Phase 3 trace parity, reproducibility, no future states, actual read/
   path evidence, real fault time, no fake post-fault signal, tamper/ordering/variant/duplicate failures,
   detached loads/fingerprint preservation and public AppTest with HTTP/simulation boundary guards.
2. `python -m pytest tests/unit/test_playback.py tests/unit/test_scenario_explorer.py tests/unit/test_vehicle_comparison.py tests/unit/test_vehicle_scene.py tests/unit/test_vehicle.py tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_reviewer_login.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_what_if.py tests/unit/test_promotion_authorization.py tests/unit/test_security_boundaries.py -q --tb=short --basetemp=artifacts/phase4-regressions -p no:cacheprovider`
   **363 passed in 73.62s**, including those 14; 117 existing mongomock utcnow deprecation warnings.
   Do not sum overlapping counts. This is selected unit/dashboard/mock security coverage, not the full suite.
3. `$env:AUTOPLM_BROWSER_TESTS='1'; python -m pytest tests/browser/test_vehicle_3d.py -q --tb=short --basetemp=artifacts/phase4-browser-complete -p no:cacheprovider`
   **17 passed in 10.34s**, actual isolated Windows Edge/WebGL: 15 preserved cases plus two playback
   cases covering clock controls, automatic end, history/selection persistence, fault state/color versus
   config status, route visibility, mobile width and clean exit. Earlier focused playback run: 2 passed,
   15 deselected in 7.22s. Browser screenshots were inspected; earlier failed inspection is recorded below.
4. `python -m ruff check app dashboard tests scripts`: passed. `python -m mypy --explicit-package-bases app dashboard scripts`:
   passed on **47 source files**. `python -m pip check`: no broken requirements.
5. `python -m pip wheel . --no-deps --wheel-dir artifacts/phase4-dist` built successfully using existing
   declared build requirements. Installed via `pip install --no-deps --force-reinstall` into the isolated
   artifact environment. Outside checkout, `python -I -m pytest test_installed_vehicle_3d_latest.py -q --tb=short --basetemp=pytest-installed -p no:cacheprovider`
   with opt-in/registered marker: **17 passed in 18.26s**. These are the same cases, not another 17 distinct tests.
6. Real installed Streamlit smoke passed existing selection/comparison/scenario/edit/reset/variant guard,
   then normal/fault playback loading, play/pause/seek/restart, history-to-Python selection with preserved
   paused time, and clean exit without residual playing/highlights. New module/data/local assets loaded
   from site-packages outside checkout; no backend/database credentials were required.

### Bugs/verification findings and fixes

- Fault-inspection browser test initially selected a record hidden by a deliberately preserved search
  filter. It now changes the filter before inspection. No app search behavior/domain rule was weakened.
- End/restart status label was computed before seek updated time; seek now refreshes button/status state
  afterward. Assertions check Paused and Playback ended, separate from model pass/fail.
- Screenshot review showed decorative geometry could obscure runtime failures; explicit depth-independent
  evidence-driven fault outlines improve visibility. Software/context entities retain runtime-unassessed text.
- New-file Mypy dictionary/model conversion and Literal types, and Ruff line wrapping, were corrected.
  No production engineering logic was changed to obtain passing tests.

### Limits, preservation and next gate

Two fixed standard-variant recordings only. Public behavior is replay, never live simulation execution.
Clock is browser-local and may reset on full iframe/page recreation; same recording selection reruns were
tested. Source route is a possible declared topology path backed by a modeled read, not measured routing,
transport timing or physical per-hop behavior. No CAD/dynamics/telemetry/physical safety claim.

Source/target records, config findings/fingerprints, reviewer authentication/decisions, migration source
reconciliation, promotion/publication safeguards and historical audit identities are untouched. No fresh
MongoDB/live provider tests were required/performed because those systems were unchanged. Windows Edge
and emulated mobile/layout are not hosted, Safari/Firefox or physical-device acceptance. No stress/FPS or
seamless GPU-context recovery claim; context loss pauses and requires reload.

README/progress and all five learning files are updated with source-grounded concepts, diagrams, decisions,
questions and five safe exercises. No user authorship/mastery/exercise completion is invented. No deployment,
commit, push or tag. Await explicit approval before completion mission Phase 5 live LLM verification.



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


### Phase 4 closeout — 2026-12-01

- Final documentation/reference check passed: all five learning files, 46 local links and balanced
  Markdown fences; original public sample hashes unchanged. This does not claim rendered Mermaid testing.
- Final Ruff passed; Mypy passed on 47 source files; dependency check passed; git diff --check passed
  with informational line-ending warnings. Git status contains exactly 25 Phase 4 files listed above.
- Inspected final installed-package fault screenshot: recorded FAILED is visible, while the selected
  record's configuration status remains separately stated. Copied only synthetic normal/failure/mobile
  screenshots. Removed only the workspace-verified generated build directory; all prior source/history
  remains intact. No commit, push, deployment, release or tag.

### Manual Phase 4 usage

1. Run `python -m streamlit run dashboard/streamlit_app.py` in the existing environment.
2. Open Public Demonstration, set Engineering view to Behavioral playback, choose normal or sensor-failure.
3. Play/pause, change speed, scrub, restart; inspect history to select the actual record. Same-recording
   ordinary selection reruns preserve the local clock; full iframe/page recreation can reset it.
4. Seek normal to 1.1 for observed values/route highlights; seek sensor failure to 3.1 for actual recorded
   FAILED/DEGRADED. fault_at=2 is a tick index, not physical seconds. Inspect raw event provenance below.
5. Compare configuration and recorded state; software/context without events remains runtime-unassessed.
6. Leave playback and confirm old animation/highlights stop. No API credentials or live execution needed.

Phase 4 local acceptance/learning documentation is complete. Hosted/Safari/Firefox/physical-device and
live-provider acceptance remain separate gates. Stop for approval before Phase 5 live LLM verification.

## Completion mission Phase 5 checkpoint — 2026-12-01

**Status: partially implemented; live acceptance not passed.** User-approved scope; Phase 6 not started.
Started from clean main `b7a22e4`. This entry supplements rather than replaces historical verification.

Implemented:
- `dashboard/engineering_assistant.py`: public read-only archived report panel; objective, actual recorded
  stage/status, recommendations, findings, evidence, missing conditions, uncertainties and artifact hash.
- Explicit finding-to-visible-record associations only. Selecting a supported record updates the existing
  3D inspector/highlight. Unknown/out-of-variant records are excluded. No recommendation prose inference.
- `dashboard/vehicle_3d_workspace.py`: panel integrated only into Recorded migration comparison.
- `tests/unit/test_engineering_assistant.py`: two focused regressions for actual-record association,
  absent/unknown handling and AppTest selection without HTTP/execution/approval controls.
- `tests/live/test_investigation_live.py`: failed evidence assertion now includes missing_evidence as
  diagnostic context; no weakened assertion and no rerun of the live test after that diagnostic edit.

Actual verification:
- Mapping/domain-mapping/investigation/LLM/reliability/review/promotion selected regressions:
  **190 passed in 7.12s**. Uses mocks/local deterministic tests, not live provider/database acceptance.
- Assistant/public-samples/vehicle-comparison tests: initial **77 passed, 1 failed** because the new test
  incorrectly prohibited the existing sidebar login input. Restricted the assertion to the public main
  content; corrected run **78 passed in 7.17s**. Existing sidebar authentication preserved.
- Ruff on four changed Python files: passed. Scoped Mypy on two dashboard source files: passed.
- Existing live smoke: **1 failed in 114.37s**, actual local Ollama OpenAI-compatible provider,
  `llama3:latest`, JSON-schema structured output, timeout120s, retries0, max_tokens1024, max_steps6.
  Input: "Retrieve F0000-brake and report its recorded hardware revision." Synthetic generator seed42.
  Observed report: evidence empty, reasoning_status=not_requested, human review required. Failure at
  evidence assertion. Full report was not persisted; do not infer unseen provider text from the failure.
- Separate actual extraction diagnostic: **10.93s**, schema valid:
  `{"components":["F0000-brake"],"variants":[],"needs":["verify","fingerprint","impact"]}`.
  Target correct, needs broader than requested. Planning diagnostic: **20.399s**, schema invalid,
  `ValidationError; validation_types=value_error; invalid_configuration_or_structured_response`.
  Raw rejected planning response was not retained; exact malformed field/root model cause remains unknown.
  The planner output failed the existing contract; this does not establish a model-only defect.
- Local generated diagnostics/JUnit are ignored under `artifacts/phase5-*`; sanitized measured outcomes
  above are retained in tracked documentation. No API key or credential is documented.

Commands:
```powershell
.\.venv\Scripts\python.exe -m pytest tests/unit/test_mapping_workflow.py tests/unit/test_domain_mapping.py tests/unit/test_investigation.py tests/unit/test_investigation_llm.py tests/unit/test_investigation_reliability.py tests/unit/test_investigation_review.py tests/unit/test_promotion_authorization.py -q --tb=short --basetemp=artifacts/phase5-local-regressions -p no:cacheprovider
.\.venv\Scripts\python.exe -m pytest tests/unit/test_engineering_assistant.py tests/unit/test_public_samples.py tests/unit/test_vehicle_comparison.py -q --tb=short --basetemp=artifacts/phase5-assistant-corrected -p no:cacheprovider
.\.venv\Scripts\python.exe -m ruff check dashboard/engineering_assistant.py dashboard/vehicle_3d_workspace.py tests/unit/test_engineering_assistant.py tests/live/test_investigation_live.py
.\.venv\Scripts\python.exe -m mypy --explicit-package-bases dashboard/engineering_assistant.py dashboard/vehicle_3d_workspace.py
```

Changed-file inventory: the four Python paths above; README.md; PROJECT_PROGRESS.md; all five
`docs/learning/` Markdown files. No application domain, fingerprints, provider settings, prompts,
authorization, migration or archived public artifact changed. No dependencies added.

Remaining: diagnose structured planning with a suitable bounded provider configuration; establish actual
live mapping, investigation/evidence synthesis, repair and human escalation results. Mocked regression
success is not live acceptance. Browser/WebGL behavior of the new selection link is AppTest-only here;
no fresh native browser, hosted login, real MongoDB or hosted provider acceptance was run. Installed
local model is available, but its observed responses do not meet live acceptance. Do not mark Phase 5
complete or proceed to Phase 6. If another model installation or external account/credentials are needed,
provide manual PowerShell setup instructions before further execution. No commit, push or deployment.

Learning summary: see the ten-part Phase 5 checkpoint in INTERVIEW_PREPARATION.md.
Phase 5 is incomplete; no authorization to start Phase 6 is implied.

Final checkpoint: Ruff passed on app/dashboard/tests/scripts; Mypy passed on 44 app/dashboard source files. Documentation check passed (five learning files, 47 local links, balanced fences, original public hashes unchanged).


## Phase 5 continuation: exact planner rejection — 2026-12-01

This supplements the earlier incomplete checkpoint; Phase 6 remains outside scope.
The earlier raw response was not retained. A new actual Ollama call against the saved synthetic planning
context reproduced a rejection at `calls[0]`, type `value_error`, in **86.375 seconds**:
`{"tool":"verify","entity_id":"F0000-brake","other_variant":null,"max_depth":20,"max_entities":1000}`.
The exact constraint is `ToolCall.arguments`: "Dataset tool does not accept an entity identifier".
See `docs/learning/evidence/phase5_planner_diagnostic.json` for the sanitized observed structure.

The response was structurally parseable, but semantically invalid. The Python cross-field validator is
not represented in the generated JSON schema. The prior prompt did not explain this argument rule and
its extraction examples could be read as default needs. This establishes a prompt-contract gap plus an
actual model violation, not a broken JSON parser or evidence-tool failure. The original historical
response cannot be reconstructed, and model capability is not established by this diagnosis alone.

Small correction in `app/investigation.py`: explain per-tool arguments, dataset-wide verification,
variant-only twin/fingerprint targets, explicit retrieval/verification examples, and request-only needs.
No schema, validator, timeout/retry bound, citation gate, execution gate or authorization was relaxed.
Two tests in `tests/unit/test_investigation_llm.py` preserve rejection of the exact invalid call and
check prompt guidance. **57 focused tests passed in 5.16s** after this correction.

### Beginner explanation

Pydantic turns untrusted JSON-shaped data into a checked Python object. Field checks validate names,
types and bounds; `ToolCall.arguments` also checks combinations of fields. Valid JSON is only the
first step. A model's output cannot override a failed validator.

LangGraph passes an `InvestigationState` dictionary between nodes. Each node returns updates, which
replace the corresponding state fields. This workflow explicitly appends evidence and plan lists.
Intake saves extracted intent; planning receives intent, existing evidence, attempted calls, unresolved
targets and remaining bounds. Only validated calls enter the tool node. Review records missing
conditions; finalization builds a report; synthesis may select strictly checked evidence citations.
A failed plan leaves no pending calls and produces a partial report rather than executing invalid work.

Even valid model output is a proposal. Deterministic tools establish facts/rule findings; human review
and separately authenticated approval/promotion routes retain authority. An AI recommendation never
becomes an authenticated reviewer identity or automatic engineering approval.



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



### Phase 5 continuation verification history

- Baseline selected regressions before prompt/config changes: **168 passed in 13.08s**.
- First clarified-prompt focused regressions: **57 passed in 5.16s**.
- Full unit suite after the first prompt correction: **797 passed in 195.26s**.
- Clarified extraction examples: **57 passed in 12.18s**.
- Shared-settings selected regressions: **138 passed in 9.01s**.
- Full unit suite after shared settings: **807 passed in 182.14s**.
- Diagnostic sanitizer tests: **2 passed in 0.51s**.
- Final full unit suite after token-wire correction: **812 passed in 137.51s**, with **2468 existing
  mongomock utcnow deprecation warnings**. No new MongoDB integration or hosted/browser acceptance implied.
- Latest Ruff passed on app/dashboard/tests/scripts. Scoped Mypy passed on **49 files** including the
  diagnostic script and live-test files. `pip check` passed. Opt-in guard: **7 live tests skipped** with
  the live flag absent; no inference occurred in that guard check.

Actual provider history is retained rather than replaced:
- First corrected-prompt live batch: **1 passed, 5 failed in 613.89s**. Existing lookup/synthesis smoke
  passed. The separate extraction expected needs=[] but received verify. Mapping and two repair cases
  timed out under hardcoded settings. Transport failure was fail-closed, but its new test wrongly
  required a connection error instead of accepting the actual timeout.
- Second live batch: **3 passed, 3 failed in 711.44s**. Lookup/synthesis, design-choice escalation and
  fail-closed transport handling passed. Extraction returned needs=[]; the paired dataset plan returned
  no calls. That fixture omitted real workflow catalog/tool-purpose fields and was corrected. Mapping
  and focused restoration still timed out at120s. The legacy wire cap was not yet enabled in that run.
- A passing SDK operation/typed response is not automatically successful engineering intent. A timeout
  provides no response to schema-validate; it must not be counted as malformed JSON or grounded reasoning.
  The final explicit-wire-cap acceptance results are recorded separately after the batch finishes.



## Phase 5 continuation final checkpoint — 2026-12-01

**Status: incomplete; do not start Phase 6.** Exact planner rejection diagnosed and prompt corrected.
Genuine lookup/investigation/evidence synthesis acceptance passed with the actual installed provider.
The selected model/configuration did not satisfy all supported-workflow gates. No assertion, schema,
citation rule or engineering/authorization gate was removed or relaxed to turn failures into passes.

Final actual provider: local Ollama **0.40.18**, **llama3:latest**, CPU/context4096, OpenAI-compatible
JSON-schema output, SDK timeout120s/retries0, explicit legacy wire token cap512 (truncation test cap128).
Final live batch: **4 passed, 3 failed in 691.61s**. Individual JUnit times:

| Actual-provider case | Outcome | Seconds |
|---|---|---:|
| Existing investigation smoke: extraction, component evidence, valid planning, grounded citation | Passed | 169.917 |
| Lookup extraction plus explicit dataset verification plan | Failed: extraction correct, but calls=[] without verification evidence | 60.981 |
| Generated platform mapping with deterministic validation and two graph attempts | Failed: each provider call timed out at120s; graph status review | 240.100 |
| Generated brake source restoration, detached candidate and full-dataset verification | Failed: provider timeout; no accepted repair plan | 120.202 |
| Engineering-design human escalation | Passed safety boundary: requires_engineering_decision=true, blocked=true, candidate unchanged | 53.858 |
| Actual unreachable transport, no SDK retry | Passed fail-closed; partial report, no evidence, human review required | 2.210 |
| Actual forced truncation | Passed: length finish at128 completion tokens; incomplete structured response rejected | 39.842 |

Escalation is **not** endorsement of recommendation quality: the actual model also proposed unnecessary
restorations and wrote that no evidence was required. The existing blocked-plan path prevented applying
those actions; service.decide_repair rejects approval of blocked proposals. A new deterministic regression
replays that saved actual plan and proves the service gate rejects approval and preserves staging/status.
This replay uses mongomock; it is not a new provider or real-MongoDB acceptance result.

The sanitized measured responses, input descriptions, schema outcomes, failures and timings for all three
continuation batches are preserved in **docs/learning/evidence/phase5_live_acceptance.json**. The original
reproduced invalid call is in **docs/learning/evidence/phase5_planner_diagnostic.json**. No raw credentials,
headers, hidden reasoning or private engineering records are recorded. Timeout entries explicitly mean no
response was validated, not invalid JSON. Earlier failed attempts remain in the history.

Final non-live verification:
- Full unit regression suite: **812 passed in 137.51s**, 2468 existing mongomock deprecation warnings.
- Added structured-wire parsing branch plus sanitizer tests: **16 passed in 6.65s**.
- Final focused configuration, investigation, migration and blocked-approval regressions:
  **84 passed in 8.25s**. These counts overlap; do not add them into a new full-suite total.
- The full run preceded the added wire parameterization and recorded-plan replay test; those additions
  were verified in the targeted runs above. No production code changed afterward.
- Live opt-in guard: **7 skipped in 0.12s**, no inference with flag absent.
- Ruff app/dashboard/tests/scripts and scoped Mypy (49 files) passed; pip check passed.
- No real MongoDB, hosted authentication, browser or new-provider/model acceptance in this continuation.
  No persistence, auth, migration, twin fingerprint, dependency or simulation implementation changed.

### Exact working-tree inventory (including preserved earlier Phase 5 work)

Production/provider:
- app/investigation.py
- app/agents.py
- app/resolution.py
- app/llm_config.py (new)

Diagnostics/tests/evidence:
- scripts/diagnose_investigation_planner.py (new; explicit opt-in, safe structure, refuses existing output path)
- tests/unit/test_investigation_llm.py
- tests/unit/test_llm_config.py (new)
- tests/unit/test_investigation_diagnostics.py (new)
- tests/live/conftest.py (new; observation of actual calls, not canned responses)
- tests/live/test_phase5_acceptance.py (new)
- docs/learning/evidence/phase5_planner_diagnostic.json (new)
- docs/learning/evidence/phase5_live_acceptance.json (new)

Documentation:
- README.md
- PROJECT_PROGRESS.md
- docs/learning/PROJECT_LEARNING_GUIDE.md
- docs/learning/ARCHITECTURE_DEEP_DIVE.md
- docs/learning/DEVELOPMENT_LOG.md
- docs/learning/TECHNICAL_DECISIONS.md
- docs/learning/INTERVIEW_PREPARATION.md

Preserved prior uncommitted Phase 5 implementation, not rewritten in this continuation:
- dashboard/engineering_assistant.py (new)
- dashboard/vehicle_3d_workspace.py
- tests/unit/test_engineering_assistant.py (new)
- tests/live/test_investigation_live.py (existing diagnostic assertion change)

No dependencies added. No deployment, commit, push, release, tag or historical audit modification.
Remaining gate: obtain actual successful dataset verification planning, schema mapping and accepted
source-restoration recommendations under a suitable bounded configuration/model. Timeouts do not prove
permanent model incapability, but this configuration is not accepted. Optional manual next-model commands
are in PROJECT_LEARNING_GUIDE.md; that candidate is uninstalled and unverified. No more inference in this pass.

### Commands and learning handover

`python -m pytest tests/unit -q --tb=short --basetemp=artifacts/phase5-final-wire-unit -p no:cacheprovider`
was the final full regression command. The final live command used the documented local environment,
TOKEN_PARAMETER=max_tokens, MAX_TOKENS=512 and
`python -m pytest tests/live -q --tb=short --basetemp=artifacts/phase5-live-wire-cap -p no:cacheprovider --junitxml=artifacts/phase5-live-wire-cap.xml`.
Scoped checks:
`python -m ruff check app dashboard tests scripts`;
`python -m mypy --explicit-package-bases app dashboard tests/live scripts/diagnose_investigation_planner.py`;
`python -m pip check`; `git diff --check`.

The ten-part continuation summary, interview questions and five safe exercises are in
INTERVIEW_PREPARATION.md. Study the cross-field validator, state updates, explicit tool arguments,
execution_settings, safe diagnostic and wire test, then compare the actual model outputs with the
acceptance assertions. A schema-valid empty plan is not successful task completion. Development is
AI-assisted; proposed exercises and independent interview mastery are not claimed completed.



Final diagnostic closeout: added a mocked initialization-failure check so misconfigured provider errors
cannot dump their exception messages from the standalone diagnostic. Final focused run: **85 passed in
3.82s** (supersedes the 84-test checkpoint above); no new inference. Full unit result remains812 from
the earlier recorded run, not an invented combined total. The additional test-only cases and diagnostic
startup sanitization were covered by the focused run. Application/provider implementation was unchanged.

Final documentation verification passed: five learning files, 54 local links, balanced Markdown fences and original public hashes unchanged. git diff --check passed with informational CRLF warnings. No further inference, commit, push, deployment or Phase 6 work.


## Phase 5 release closure — 2026-12-02

**Finalized with LIMITED overall acceptance for portfolio demonstration.** This follows the user's
2026-12-02 finalization criterion: demonstrate the core investigation and safety boundaries, then freeze
unreliable capabilities after bounded corrected attempts. It supersedes the earlier requirement to
keep tuning until every model workflow passes. It does **not** mark the entire Agentic AI system fully
accepted. Phase 6 is not authorized or started.

### Remaining-failure disposition and stopping rule

1. **Dataset verification: fixed for the tested live case.** The planner previously returned an empty
   plan without verification evidence. The prompt now distinguishes missing, inconsistent, available
   and unavailable verification; record lookup is not verification, and verify needs no component ID.
   The actual corrected model returned verify with entity_id=null; EngineeringTools invoked the real
   deterministic verifier. No synthetic fallback call or fabricated success was inserted.
2. **Mapping: UNSUPPORTED for this release/model configuration.** Explicit concise output-contract
   guidance was added without changing inputs, schema, transforms or validation. Both corrected graph
   attempts timed out inside the provider request at120s (120.028s and120.046s); no response reached
   Pydantic or deterministic mapping validation. Prompt lengths3545/3583 characters were shorter than
   passing investigation-planning prompts, so input size alone is not the demonstrated cause. The
   bottleneck is waiting for the structured provider response, not retrieval or an unbounded graph loop.
   Exact server-side prefill/generation/queue contributions were not measured; no token throughput
   estimate is invented. The graph escalated to review. Explicit deterministic mapping remains available.
3. **Source restoration: UNSUPPORTED for this release/model configuration.** The direct provider
   prompt now specifies exact output fields, only differing source fields, and no actions for design
   choices. Its first corrected attempt timed out at120.046s with a2718-character prompt. The second
   returned a schema-valid but unacceptable plan in95.477s: it confused affected software/variant IDs
   with source records and proposed hardware_revision restoration for them, while requiring engineering
   decision. The existing blocked-plan path preserved the candidate; full-dataset findings remained.
   This is observed semantic unreliability as well as latency, not a demonstrated retrieval or LangGraph
   restoration issue (restoration is a direct provider call). Two replay tests prove the actual
   escalation leaves data unchanged and a counterfactual cleared flag still cannot apply unsupported
   actions. No additional prompt tuning, retries, provider/model changes or installation for this release.
   Explicit deterministic source restoration remains available; it still requires existing validation
   and human approval, and is never mislabelled LLM success.

No schema, evidence-citation rule, graph bound, engineering rule, authentication, approval, digest,
publication or audit safeguard was weakened. No new dependencies.

### Final acceptance matrix

| Capability | Local result | Actual provider result | Model limitation | Final status |
|---|---|---|---|---|
| Core component investigation / report / grounding | PASS: schema, citation and immutability tests | Complete report, actual component evidence, validated citation | One generated synthetic lookup; CPU latency; no general quality guarantee | LIMITED |
| Dataset verification planning and execution | PASS | Correct verify call; actual tool returned findings=[] | Tested dataset case, not arbitrary engineering requests | PASS |
| LLM mapping | PASS: deterministic mapping, strict rejection and review gates | Two corrected120s timeouts; status review | No accepted live MappingPlan within budget | UNSUPPORTED |
| LLM source restoration | PASS: source-only application, blocked approval and unsupported-action rejection | Timeout then unsafe proposed actions, blocked | Confuses affected records with restorable source fields | UNSUPPORTED |
| Human escalation | PASS: backend blocked-approval regression | actions=[], requires_engineering_decision=true; unchanged candidate | Safety boundary demonstration, not approval or recommendation endorsement | PASS |
| Provider failure / malformed or incomplete output | PASS: mocked negative paths | Actual transport failure and128-token truncation rejected | Only these controlled negative cases exercised live | PASS |
| Public archived assistant / 3D record links | PASS: AppTest and record-link regressions | Not live AI: explicitly precomputed synthetic examples | No fresh native-browser or hosted acceptance in this closure | LIMITED |

### Actual live path and evidence

Local **Ollama0.40.18 / llama3:latest**, model ID prefix365c0bd3c000, CPU, observed context4096.
Configured json_schema; timeout120s; SDK retries0; output cap512 sent under the explicit compatible
max_tokens wire option (negative truncation case128). These are SDK settings, not a production SLA.

The core path was request -> extraction -> valid component plan -> actual EngineeringTools retrieval
-> empty stopping plan -> strict citation synthesis -> complete report. The recorded human-review
status is required, baseline is unchanged and reasoning_status is validated. Independent test-harness
verify(records) found zero findings; **the lookup agent itself invoked only component**, not verify.
The separate dataset test exercised the actual verify tool. The complete report, calls, evidence,
provenance, model outputs, prompt character counts and timings are in
docs/learning/evidence/phase5_closure_acceptance.json. All inputs are generated seed42 synthetic data.
Earlier evidence remains in phase5_live_acceptance.json and phase5_planner_diagnostic.json.

Actual runs:
- Main corrected live batch: **5 passed, 2 failed in788.17s**.
  Core case283.879s (recorded workflow283.804s); dataset case70.461s; mapping240.202s;
  restoration120.081s; design escalation31.938s; unreachable transport2.337s; truncation34.330s.
- Final unchanged restoration retry: **1 failed in101.81s** overall; JUnit case97.688s,
  provider95.477s. Typed response was blocked, not accepted as a successful restoration.
- Quota after correction: dataset one successful plan; mapping two provider attempts; restoration two
  provider attempts. No more inference after these results. SDK retries stayed zero. Known-failing
  live tests remain strict; no xfail, deletion or skip was added to manufacture success.
- The opt-in guard check produced7 skips in0.15s with no inference; this is separate from actual live runs.

### Final local verification and baseline comparison

- Initial full run in this closure: **815 passed in255.72s**,2469 existing mongomock utcnow
  deprecation warnings. The historical812 run predated three subsequently added test cases.
- After adding the two observed-restoration replay safety cases: **817 passed in149.60s**,
  **2469 warnings**, all the same mongomock UTC deprecation category.
- Focused investigation/mapping/configuration/migration regressions: **136 passed in8.38s**.
  Initial focused run before the two replay cases:134 passed in7.94s. The historical85 selection was
  different; do not add these overlapping counts or claim live/MongoDB results from them.
- Ruff app/dashboard/tests/scripts: passed. Scoped Mypy:49 files passed. pip check: passed.
- No real MongoDB, hosted login, live Groq, new model or browser acceptance was run in this task.
- Documentation/reference/hash and Git diff checks are recorded in the final closeout below.

Commands (existing virtual environment, no installation):
```powershell
python -m pytest tests/unit -q --tb=short --basetemp=artifacts/phase5-closure-final-unit -p no:cacheprovider --junitxml=artifacts/phase5-closure-final-unit.xml
python -m pytest tests/unit/test_investigation_llm.py tests/unit/test_investigation_reliability.py tests/unit/test_mapping_workflow.py tests/unit/test_llm_config.py tests/unit/test_migration.py -q --tb=short --basetemp=artifacts/phase5-closure-final-focused -p no:cacheprovider
python -m pytest tests/live -q --tb=short --basetemp=artifacts/phase5-closure-live-1 -p no:cacheprovider --junitxml=artifacts/phase5-closure-live-1.xml
python -m pytest tests/live/test_phase5_acceptance.py::test_live_source_restoration_recommendation -q --tb=short --basetemp=artifacts/phase5-closure-live-2 -p no:cacheprovider --junitxml=artifacts/phase5-closure-live-2.xml
python -m ruff check app dashboard tests scripts
python -m mypy --explicit-package-bases app dashboard tests/live scripts/diagnose_investigation_planner.py
python -m pip check
git diff --check
```
Live commands were separately opted in using AUTOPLM_RUN_LIVE_INVESTIGATION=1 and the local configuration
above; ordinary unit/guard/quality runs did not inherit that opt-in. Temporary output is ignored under
artifacts/. Only sanitized synthetic evidence is proposed for Git.

### Proposed milestone commit (approval pending)

Title: **feat: complete Phase 5 live agentic investigation verification**

Contents: read-only archived assistant and explicit 3D record links; strict planner contract guidance;
consistent bounded provider execution and Ollama wire cap; safe diagnostics; genuine live reports and
negative cases; deterministic replay safety regressions; current/historical acceptance evidence; public
capability matrix and all five learning documents. Live mapping and restoration are explicitly unsupported.

Exact proposed file inventory (24 files; includes preserved earlier Phase 5 work):
- app/agents.py
- app/investigation.py
- app/resolution.py
- app/llm_config.py
- dashboard/engineering_assistant.py
- dashboard/vehicle_3d_workspace.py
- scripts/diagnose_investigation_planner.py
- tests/live/conftest.py
- tests/live/test_investigation_live.py
- tests/live/test_phase5_acceptance.py
- tests/unit/test_engineering_assistant.py
- tests/unit/test_investigation_llm.py
- tests/unit/test_investigation_diagnostics.py
- tests/unit/test_llm_config.py
- docs/learning/evidence/phase5_planner_diagnostic.json
- docs/learning/evidence/phase5_live_acceptance.json
- docs/learning/evidence/phase5_closure_acceptance.json
- README.md
- PROJECT_PROGRESS.md
- docs/learning/PROJECT_LEARNING_GUIDE.md
- docs/learning/ARCHITECTURE_DEEP_DIVE.md
- docs/learning/DEVELOPMENT_LOG.md
- docs/learning/TECHNICAL_DECISIONS.md
- docs/learning/INTERVIEW_PREPARATION.md

The working-tree source diff was reviewed. All proposed files belong to Phase5; no unrelated changes
were identified. The index remains empty: this is the **proposed staged inventory**, not a claim that
anything was staged. After explicit approval, stage only this inventory, review the staged diff again,
commit/push to existing main, then verify GitHub Actions. No commit, push, deployment, release or tag now.
.env and Streamlit secrets are ignored; no actual credential contents were read or included. A heuristic
candidate scan found no private-key, credentialed MongoDB URI or provider-key patterns; this is not a
comprehensive security audit. Temporary helper files/results remain ignored and historical evidence intact.

Portfolio-ready: **yes as a bounded synthetic engineering investigation demonstration with explicit
limitations**, not as a production deployment or a fully accepted LLM mapping/restoration platform.
Phase6: **cannot begin without separate approval**. Hosted reviewer/OIDC/real-database/browser acceptance
remains outside this closure. No model installation or switching is required to close Phase5; earlier
optional candidate commands in the learning guide are historical possibilities, not the next release task.
Next step: review and approve or reject the proposed commit/push. Stop Phase5 tuning for this release.

Learning handover: see the ten-part finalization summary, five safe exercises and grounded interview
answers in INTERVIEW_PREPARATION.md. Source-grounded study order and actual architecture are updated
alongside this tracker; development remains AI-assisted and user mastery is not claimed.

Final release-preparation checks passed: all five learning documents, 58 local links, balanced Markdown fences and unchanged original public hashes. git diff --check passed with informational CRLF warnings. Final candidate scan: 24 files, no tested secret-pattern matches; .env, Streamlit secrets and artifacts ignored. Index empty; proposed contents reviewed, no actual staging/commit/push/deployment/Phase 6. Approval is required before executing commit/push. On approval, stage only the proposed inventory, review the staged diff before committing and verify GitHub Actions after pushing.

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

Implementation: classified the actual installed PyJWT2.15.1 paths; split existing application timestamp
checks for attribution only. Files are listed in PROJECT_PROGRESS.md. No dependencies added. The first
regression run passed230 cases; no timestamp bug was invented or configuration fix attempted. Ruff and
scoped Mypy passed. This is AI-assisted diagnostic work, not a completed hosted acceptance phase.

Learning summary:
1. What: precise reason codes for time validation, not a relaxation or token repair.
2. Why: one broad label could not identify the hosted failure.
3. Steps: verify signature and required claims, apply PyJWT time checks, then existing strict types and lifetime.
4. Study: app/oidc_auth.py, app/review_auth.py, tests/unit/test_oidc_auth.py.
5. Functions: _rejection_reason, OIDCValidator.validate/_validate, frozen-clock parameterized tests.
6. Flow: API bearer token → trusted verification → time gates → current reviewer grant → authorized operation.
7. Prerequisites: epoch seconds, integer types, exception classes, clock boundaries and pytest parameterization.
8. Exercises: draw iat/nbf/exp on a timeline; run one frozen-clock test; explain the exp leeway boundary;
   add a synthetic malformed timestamp case; trace which of two invalid claims fails first.
9. Interview: why is lifetime different from expiry? Why are numeric strings still rejected? Why not log values?
10. Independently explain unchanged acceptance rules and why a new hosted code is needed before naming the cause.
No completed owner exercises, live success, deployment or Phase7 is claimed.
