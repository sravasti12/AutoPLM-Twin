# Phase 0 — 3D portfolio release audit and implementation proposal

Audit date: **2026-11-29**, source checkpoint **c191032** on main. **Phase 0 only. No 3D implementation,
dependency installation, commit, push, deployment, release tag or external account change is authorized by
this checkpoint. Phase 1 awaits explicit approval.**

The existing uncommitted PDF/architecture documentation is preserved. Historical November 14 test and
hosting results are evidence from that date, not fresh verification of the current deployment.

## 1. Why the public application is tables-first

| Inspected source | Actual finding |
|---|---|
| `dashboard/streamlit_app.py` | Public Demonstration directly calls render_public_workspace. Interactive 2D Vehicle belongs to private_pages, visible only after backend reviewer authorization. Its records are loaded through protected job/report APIs. |
| `dashboard/public_workspace.py` | Renders migration/twin JSON, investigation evidence and provenance tabs. It never invokes render_vehicle, a custom canvas, or a 3D scene. |
| `dashboard/vehicle_workspace.py` | Existing reviewer workspace declares a Streamlit v1 custom component, supplies SVG and receives selected record IDs. Original/proposed selection and in-memory assessment already work. |
| `dashboard/vehicle_component/index.html` | Only an SVG host with click/keyboard selection and Streamlit postMessage plumbing. No Three.js, WebGL, OrbitControls, glTF loader, camera or animation engine exists. Its fixed 800px minimum SVG width also needs attention for mobile fallback. |
| `pyproject.toml` | Packages app/public_data JSON, theme.css and vehicle_component/*.html. It does not package future JS/vendor/model assets. |
| `app/public_samples.py` and catalog | Two integrity-checked, allowlisted recorded projections. They carry summary fingerprints/differences, limited evidence and record summaries—not complete original/target entity catalogs, dependency edges, placements or simulation traces. |
| `scripts/build_public_samples.py` | Builds snapshots only from seeded synthetic data and deterministic offline reports; does not export MongoDB records. |
| `dashboard/theme.css`, `.streamlit/config.toml` | Current design is deliberately light. The newly requested graphite/cyan presentation is future Phase 7 work, not an already implemented theme. |

**Root cause:** missing public visualization integration and an absent 3D renderer, plus reviewer-only
placement of the existing 2D feature. Missing 3D assets cannot be fixed by a deployment restart: they do
not exist in the source. A stale hosted revision may be an additional issue, but is not needed to explain
the current behavior. The current hosted revision/browser state was not independently established in this
audit; a public web fetch was unavailable. No new hosted screenshot or live authentication is claimed.

## 2. Reusable architecture and actual gaps

| Capability | Existing / reusable | Remaining work |
|---|---|---|
| Electronic and mechanical contracts | Typed hardware/software/platform/variant/BOM/change/part/assembly models; mechanical fixtures and rules. | Production synthetic generator/public snapshots do not supply the mixed mechanical example used by tests. A reviewed, explicitly synthetic public fixture is needed before assigning mechanical record metadata to meshes. |
| Twins and comparison | build_twin, compare_twins, fingerprints and exact ECU paths; mechanical product structure. | Visualization adapter for source, target, presence changes and per-record before/after evidence. No comparison logic in JavaScript. |
| Dependency graph | Typed MultiDiGraph, explicit/derived provenance, variant context, diagnostics, bounded reverse traversal. | Project actual graph relationships into a scene; show direction, provenance and truncation rather than inventing connectivity. |
| Isolated what-if | Typed whole-record changes, baseline digests, stale detection, verification, impact and discard. | Public fixed/bounded synthetic scenario UI and packaged baseline data. No private record edits or anonymous protected API calls. |
| Existing visual adapter | dashboard.vehicle.vehicle_view maps actual records, relationships, revisions and assessment paths; vehicle_svg is selectable. | Reuse its semantics while adding a typed 3D scene contract; keep change state separate from verification status. Current unchanged grey is not proof of verified compatibility. |
| Behavioral model | SimPy records time/component/state/signal events for speed_sensor, gateway, brake and cluster; optional fault_at; ticks bounded by existing model. | Browser playback/time controls and explicit component-function mapping. Events do not contain measured per-edge packet routes/latency. Do not fabricate transport events or animate arbitrary graph paths as measured signals. |
| Investigations | Bounded LangGraph, deterministic tools, provider abstractions, evidence/citation validation and offline examples. | Public evidence panel integrated with selection; actual live-model acceptance remains separate. Existing OpenAI/OpenAI-compatible support does not establish a configured local model. |
| Human review and security | Approved-baseline service, reports, atomic ACCEPT/REJECT/history, Auth0/JWT validation, current reviewer grants, quotas/locks, fail-closed startup. | Account-owner hosted configuration/browser acceptance; no security redesign needed for 3D. |
| Deployment/testing | Python 3.13, editable package, native Render and public packaged snapshots; existing UI/domain/API tests and CI. | Vendor JS asset packaging, actual WebGL browser tests, performance measurements and later approved hosted acceptance. No npm/React frontend or 3D asset pipeline currently exists. |

Important: a compatible proposed version may pass engineering rules while still differing from the captured
source. The compatible **expected** software-update demonstration must use consistent source/target
expectations, as existing migration regressions do. It must not relax reconciliation or rewrite historical
source data to make a target-only change pass.

## 3. Recommended Three.js integration

Extend the existing custom-component architecture, retaining the SVG path as fallback and a regression
baseline. Do not migrate the dashboard to React or add a frontend hosting service.

```text
Reviewed packaged synthetic baseline / protected authorized records
    -> existing verify / build_twin / compare_twins / dependency / assess / simulate
    -> typed Python presentation adapter (records, statuses, differences, edges, evidence, trace)
    -> Streamlit custom component JSON
    -> Three.js meshes + OrbitControls + Raycaster + local presentation controls
    -> selected record ID returned to Python -> synchronized inspector
```

- **Assets:** author a low-poly procedural generic body/chassis/wheels/interior. Decorative geometry is
  non-engineering and not assigned fictitious IDs, suppliers or physical dimensions. Place actual records
  using explicitly illustrative, unitless layouts. Do not require a GLB or OEM model to achieve recognition.
- **Runtime:** select and pin one tested Three.js release; vendor its complete module dependency closure,
  matching OrbitControls, MIT notice and version/hash manifest. Local module imports/import map or a small
  checked-in bundle avoid CDN availability and mixed-version addons. No exact revision is claimed installed
  during Phase 0. Retain third-party attribution; do not silently assign a project-wide license.
- **Contract:** Python computes record membership, supported status, finding association, comparison and
  impact. Include explicit source/target values, provenance, unassessed flags and scenario/variant context.
  Unknown values remain unavailable. Never send credentials or private data to a public scene.
- **Interaction:** camera/hover/layers/transparency/explosion remain client-local; only meaningful selection
  changes cross the component boundary. Keep stable keys, dispose old GPU resources/listeners on rerenders,
  validate incoming IDs, use textContent for labels, and avoid component-triggered rerun loops.
- **Controls:** orbit/zoom/pan; reset and five camera presets; search/list/canvas synchronized selection;
  tooltip/inspector; body visibility/opacity; mechanical/electronics/dependency toggles; exploded separation.
  Expanded layout satisfies the fullscreen-or-expanded requirement if iframe fullscreen permission is absent.
- **Status:** separate verification verdict from change/impact state. Red requires actual failing findings;
  green means applicable modeled checks passed, never approval; amber means review/exposure; grey means
  missing/unassessed/inactive; cyan is selection/dependency emphasis, not a new engineering verdict.
- **Public isolation:** do not simply expose the private vehicle workspace or its job API. Package a separate
  small, reviewed synthetic baseline/manifest for the visual demo, validating models and hashes locally.
  Preserve the current two public sample schemas/hashes rather than silently widening their allowlist.
  Later public what-if/simulation controls operate only on bounded copies of those synthetic records, not
  protected execution endpoints, arbitrary uploads, MongoDB or live LLMs.
- **Replay:** the later simulation adapter maps real trace timestamps/function IDs to actual component IDs.
  Show recorded state changes. Pulse only explicitly justified producer/consumer events; otherwise mark
  edge transit unavailable. The illustrative geometry does not create new physical/vehicle behavior.

Official references: [OrbitControls](https://threejs.org/docs/pages/OrbitControls.html),
[Three.js documentation](https://threejs.org/docs/),
[Three.js MIT license](https://github.com/mrdoob/three.js/blob/dev/LICENSE).

## 4. Proposed file changes, gated by phase approval

No file in this table is being implemented by Phase 0.

| Phase | Exact proposed paths | Purpose |
|---|---|---|
| 1 | `dashboard/vehicle_component/index.html`, new `vehicle3d.js`, `vehicle3d.css`, `vendor/` and `ASSETS.md` beneath that directory | Procedural renderer, interaction, pinned local dependencies/license/provenance, SVG fallback. |
| 1 | New `dashboard/vehicle_scene.py`, `dashboard/vehicle_3d_workspace.py` | Typed presentation payload and reusable public/private renderer wrapper. |
| 1 | New `app/demo_scenarios.py`, `app/public_data/vehicle_baseline_v1.json`, `app/public_data/vehicle_manifest_v1.json` | Fixed, curated synthetic baseline loading and integrity; do not alter the existing public sample catalog contract. |
| 1 | `scripts/build_public_samples.py`, `dashboard/public_workspace.py`, `pyproject.toml` | Reproducible synthetic visual baseline generation, prominent public scene and recursive JS/CSS/vendor asset packaging. |
| 1 | New `tests/unit/test_vehicle_scene.py`, `tests/browser/test_vehicle_3d.py`; existing `test_vehicle.py`, `test_public_samples.py` | Data/status mapping, public isolation, actual WebGL/control/selection/fallback/installed-package checks. Browser test tooling is selected only after installed tools are checked. |
| 2 | Scene/workspace/component above; `dashboard/vehicle_workspace.py`, related scene/browser tests | Authoritative twin comparison overlay, synchronized views and before/after inspector. |
| 3 | `app/demo_scenarios.py`, visual baseline assets/generator, public workspace and tests | Bounded eight-scenario catalog and mixed mechanical synthetic fixture; call existing domain functions. |
| 4 | Scene adapter/component/public workspace and tests | Actual trace playback and event history. Touch `app/twin.py` only if a demonstrated trace-contract gap requires a separately tested, backward-compatible extension. |
| 5–6 | Existing investigation/reviewer workspaces and related tests only where a demonstrated gap exists | Evidence-to-selection integration, live-model/hosted acceptance. No assumed auth/backend rewrite. |
| 7 | `dashboard/theme.css`, `.streamlit/config.toml`, main and 3D workspaces | Coordinated graphite/cyan theme and responsive layout; do not mix it prematurely with the existing light CSS. |
| 8–10 | Focused regressions, `.github/workflows/ci.yml`, packaging/deployment files only if needed | End-to-end acceptance, asset smoke checks and explicitly approved hosted release. |
| Every approved phase | `README.md`, `PROJECT_PROGRESS.md`; asset and demo docs as relevant | Actual status/results/limits; final README restructuring is Phase 11, not this audit. |

## 5. Sequence and estimated complexity

Complexity is relative engineering effort, not a promised delivery date or measured performance result.

| Phase | Work | Complexity / release dependency |
|---|---|---|
| 0 | Current audit, reusable contracts and acceptance proposal | Complete after this report; approval required for Phase 1. |
| 1 | Public, installed-package, data-driven 3D vertical slice and required controls/fallback | **High**: renderer lifecycle, record mapping, iframe events, assets and browser acceptance. |
| 2 | Source/target/overlay, responsive paired views and camera synchronization | **Medium–high**, depends on Phase 1. |
| 3 | Eight supported synthetic scenarios, mixed mechanics and bounded what-if controls | **Medium–high**, depends on validated fixtures, not new compatibility rules. |
| 4 | Trace-driven playback, timeline and justified signal/state highlighting | **Medium**, constrained by actual trace semantics. |
| 5 | Actual mapping/investigation/synthesis/repair live-provider acceptance and evidence panel | **Externally gated**: verified model/provider availability. If installation/credentials are needed, stop with exact PowerShell instructions as requested; do not manufacture live results. |
| 6 | Hosted login, independent JWT/grants and persistent ACCEPT/REJECT acceptance | **Externally gated/high**: account-owner settings and real browser identity required. |
| 7 | Responsive dark engineering workstation presentation | **Medium**, preserve all workflows and contrast. |
| 8 | Ten-scenario engineering-change acceptance | **Medium**, reuse existing tests and add demonstrated gaps only. |
| 9 | Complete local/database/live/browser/installed-package/CI evidence | **High**, software rendering alone cannot establish normal GPU performance. |
| 10 | Approved deployment and actual public hosted 3D browser acceptance | **Externally gated**, mandatory; local success is insufficient. |
| 11 | Concise portfolio README, actual screenshots and recruiter/interview scripts | **Medium**, preserve existing history in progress/docs. |
| 12 | Final checklist and explicit release decision | No v1.0.0 tag or release without approval; incomplete gates stay incomplete. |

## 6. Phase 1 acceptance criteria

1. Default public landing content prominently renders an actual WebGL vehicle from the installed package,
   with no login, protected API request, MongoDB lookup, live provider call or external CDN dependency.
2. Body, chassis and wheels form a recognizable generic passenger vehicle; decorative elements are clearly
   separated from selectable engineering records. Library/geometry provenance is recorded.
3. All requested camera presets, orbit/zoom/pan/reset, expanded view, search, two-way selection, hover,
   body opacity, category/edge toggles and adjustable explosion work in real desktop and touch/mobile browsers.
4. Every selectable entity resolves to the current synthetic baseline/variant or an explicit missing identifier.
   Inspector fields absent from source show unavailable; no invented suspension/battery/supplier details.
5. Findings/edges/statuses originate from existing Python domain results. Selection cannot mark a component
   verified. Unknown/unassessed states have text and color. Metadata and labels are safely encoded.
6. Stable rerenders preserve intended selection/camera, multiple instances remain isolated, stale identifiers
   are rejected, and resources/listeners do not accumulate. The existing 2D behavior remains available.
7. Actual packaged JS/module imports load from outside the checkout; no local Windows paths or dangling
   vendor imports. Missing assets/WebGL produce a readable, selectable 2D fallback, not silent failure.
8. Browser checks demonstrate visible canvas, camera changes, raycast/list synchronization, layers, opacity,
   explosion, mobile layout and no significant console errors, with screenshots and measured load/frame data.
   Start with a bounded one-fleet, low-poly scene, capped pixel ratio and rendering only when needed; report
   actual performance/device details rather than inventing frame-rate claims.
9. Focused tests, relevant migration/twin/security regressions, Ruff, scoped Mypy and git diff checks pass.
   Document actual counts and any skipped/unavailable browser tests. Preserve fingerprints and both existing
   public sample hashes. No phase closes on mocked canvas assertions alone.

Later comparison/scenario/playback/AI/reviewer layers must be explicitly marked unavailable until their
corresponding phases pass; do not advertise them as completed in Phase 1. Full-release acceptance additionally
requires real live-provider, hosted reviewer and deployed 3D verification from the supplied mission.

## 7. Fresh Phase 0 evidence and limitations

Executed in the existing environment:

```powershell
python -m pytest tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_dependencies.py tests/unit/test_mechanical.py tests/unit/test_what_if.py tests/unit/test_engineering.py tests/unit/test_migration.py -q --tb=short --basetemp=artifacts/phase0-3d-audit -p no:cacheprovider
```

**213 passed in 32.12s.** This independently exercises reusable public isolation, 2D selection/view models,
dependency/mechanical/what-if/twin/engineering/migration behavior. It is not a fresh complete-suite, real
MongoDB, live LLM, current remote CI, current hosted login or 3D browser result. The documented 735/1/12
totals remain historical. Source inspection confirms no existing 3D code/dependency/model asset and no
public call to the 2D workspace. `.env` and `.streamlit/secrets.toml` are ignored by Git; neither was read.

Only this audit document and small synchronized README/progress updates belong to Phase 0. The previous
uncommitted documentation/PDF is preserved. No source, fixtures, dependencies, sample hashes, auth rules,
database permissions, account settings, deployment or release tags changed. Next action is explicit Phase 1
approval, not autonomous implementation of the remaining mission.
