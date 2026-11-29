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
