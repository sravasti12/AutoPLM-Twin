# AutoPLM Twin implementation progress

All engineering data and behavior in this project are synthetic.

## Permanent learning documentation setup (2026-11-29)

**Status: documentation prerequisite established; Phase 1 still requires explicit approval.** Preserved all
existing uncommitted Phase 0/project-guide/PDF/architecture changes. No application code, tests, dependency,
secrets, deployment, database privilege/history, commit, push or tag was changed by this setup.

Created five files under docs/learning/: PROJECT_LEARNING_GUIDE.md, ARCHITECTURE_DEEP_DIVE.md,
DEVELOPMENT_LOG.md, TECHNICAL_DECISIONS.md and INTERVIEW_PREPARATION.md. Added root AGENTS.md
so future repository work maintains them with README/progress after each approved phase. Updated README
links and this tracker. These eight files are this setup's changes, separate from previous uncommitted docs.

Content: beginner concepts and source-grounded study order; actual component paths/classes/functions,
inputs/outputs/dependencies/communication/errors/tests and Mermaid diagrams; append-only phase log and
completion template; ten status-tagged technical decision records; 30 interview questions/answers and a
ten-part Phase 0 learning summary with five safe exercises. Added a ten-part learning-setup summary and
an initial study roadmap; final source-specific learning handover is future work, not falsely marked done.

Phase 0 findings are incorporated: public snapshot tabs do not invoke a renderer; private vehicle is SVG;
Three.js/3D assets are absent; existing domains/what-if/graphs/traces can be reused but unsupported physics,
compatibility and transport routes cannot be invented. Three.js versus Plotly is a documented proposal,
not implemented/approved work. Historical alternatives/rationale are labeled retrospective analysis rather
than fabricated design history. Codex-assisted code is not attributed as independently authored by the owner;
proposed exercises/mastery outcomes are not claimed completed.

Commands: focused source/document inspection; offline learning-document link/path/symbol/structure checks;
git diff --check. No unit/integration/browser/LLM suite was rerun for documentation-only changes. Phase 0's
213 passes in 32.12s are imported evidence from its actual run; November 14's 735/1/12/CI results remain
historical. Current hosted reviewer/live-provider/3D browser acceptance remains unverified.

Final offline documentation validation passed: five files, ten resolved local links, 38 existing source paths,
31 referenced test files and 40 source symbols; 30 interview questions, ten decisions, five Mermaid blocks
and ten Phase 0 summary sections confirmed. Markdown fences balance; git diff --check passed with an
informational pre-existing LF/CRLF warning. This does not claim Mermaid/browser rendering or application
test execution. Next step: owner reviews the learning baseline and approves Phase 1 before any renderer
implementation. After each approved phase,
append history, refresh affected diagrams/decisions/questions and provide/preserve the ten-part learning
summary with 3–5 exercises. Do not defer maintenance until the end of the project.

## 3D portfolio release mission — Phase 0 audit (2026-11-29)

**Status: audit and implementation proposal complete; Phase 1 not started and requires approval.** Mission
explicitly overrides the earlier autonomous completion authorization: one phase at a time, no commit/push,
external changes, deployment, v1.0.0 tag or release without explicit approval. Current source checkpoint is
c191032. Preserved pre-existing uncommitted ARCHITECTURE.md, README.md, PROJECT_PROGRESS.md and
docs/ARCHITECTURE.md, docs/PROJECT_GUIDE.md, docs/AutoPLM_Twin_Project_Guide.pdf changes.

Inspected actual frontend/public loaders/component, core models/twin/dependency/mechanical/what-if/SimPy,
agent/provider/service/API boundaries, persistence/security architecture, synthetic builder/tests and packaging/
CI/deployment docs. Confirmed root cause: public_workspace renders JSON/evidence only; streamlit_app exposes
Interactive 2D Vehicle only to reviewers. vehicle_component/index.html is SVG/postMessage, not WebGL, and
packaging includes only component HTML. No Three.js/OrbitControls/model assets exist. Current public sample
projections are intentionally too narrow to reconstruct full scenes. A deployment restart alone cannot add 3D;
actual current hosted revision was not established (public web fetch unavailable).

Reusable behavior: authoritative component/variant/provenance adapter, independent verification/comparison,
typed contextual dependency paths, isolated assessments, mechanical fixtures and actual SimPy events. Gaps:
public synthetic full-scene contract/fixture, procedural renderer/controls and vendor asset packaging, browser
acceptance, trace playback and public scenario integration. Explicitly distinguish compatible expected updates
from target-only drift; don't relax migration validation. SimPy does not record measured per-edge transport,
so arbitrary packet-route animation would invent evidence. Decorative geometry is never an engineering record.

Proposal in docs/PHASE0_3D_AUDIT.md covers each mission phase, exact proposed files, relative complexity,
safe synthetic isolation, pinning/attribution, responsive component lifecycle, performance measurement,
authoritative status rules and Phase 1 acceptance gates. Recommend extending the existing Streamlit v1
component with locally packaged, version-matched Three.js/OrbitControls/Raycaster and procedural generic
geometry, preserving SVG fallback and existing backend safeguards. No React replacement, OEM asset download,
new backend engine or CDN-only runtime. Other phase capabilities remain unimplemented until approved/tested.

Fresh command: `python -m pytest tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_dependencies.py tests/unit/test_mechanical.py tests/unit/test_what_if.py tests/unit/test_engineering.py tests/unit/test_migration.py -q --tb=short --basetemp=artifacts/phase0-3d-audit -p no:cacheprovider`:
**213 passed in 32.12s**. Full 735/1/12 historical totals are not claimed rerun. No new 3D/browser/live-provider/
MongoDB/remote-CI/hosted-auth acceptance was performed. Git confirms .env and .streamlit/secrets.toml ignored;
no secret file contents were read. Official Three.js controls/license references were checked for the proposal.

Phase 0 files: new docs/PHASE0_3D_AUDIT.md; synchronized additions to README.md and PROJECT_PROGRESS.md.
No production/test/dependency/fixture/sample/permission changes. No commit, push, deployment or tag.
Remaining blockers: Phase 1 approval; later configured live model and account-owner hosted identity/deployment
access; actual installed-package/mobile/desktop/hosted WebGL acceptance. Next step is Phase 1's public
data-driven 3D vertical slice only after user approval. Do not silently proceed into it.

## Project PDF and complete architecture documentation (2026-11-14)

Inspected source checkpoint c191032, current entry points/CLI/contracts/domain services/security boundaries,
existing documentation and an AST inventory of all 39 application/dashboard/script Python modules.
Created docs/ARCHITECTURE.md with a complete module catalog, inputs/outputs and callers, Mermaid system/
migration/review diagrams, source-to-staging-to-publication flow, twin/dependency/what-if isolation,
investigation/evidence/decision flow, 22-collection persistence map, authentication and operational limits.
Historical root ARCHITECTURE.md is preserved and now points to the complete current reference.

Created docs/PROJECT_GUIDE.md and its standalone six-page docs/AutoPLM_Twin_Project_Guide.pdf: project
overview, technology roles, architecture, locked Python/MongoDB/FastAPI/Streamlit setup, public and reviewer
usage, migration/twin/what-if/investigation/review walkthroughs, CLI commands, tests and troubleshooting.
The guide clearly distinguishes prior verified results from current documentation checks, synthetic/domain
limits, optional live LLM behavior and unverified hosted reviewer configuration. README.md links all three.

Exact files created/modified: docs/ARCHITECTURE.md, docs/PROJECT_GUIDE.md,
docs/AutoPLM_Twin_Project_Guide.pdf, ARCHITECTURE.md, README.md and PROJECT_PROGRESS.md.
No application source, tests, dependency manifests, database records or deployment configuration changed.
No commit, push or deployment performed for this documentation request.

Verification: all 39 Python modules appear in the architecture reference; companion document links resolve;
Markdown code fences balance; PDF parses as six A4 pages, 170882 bytes, with 13872 extracted characters and
all required overview/architecture/setup/usage/testing/deployment sections. Rendered all six PDF pages to an
ignored contact sheet and visually checked layout, tables, code blocks, cover and footers. No empty pages.
git diff --check passed. No unit/integration suite was rerun for documentation-only work; historical 735
passes/one provider skip remain labeled as prior evidence rather than new results.

The initial installed-browser print command was unavailable. Used ReportLab/pypdf/pypdfium2 only in an
isolated ignored artifacts/pdf-tools-venv environment to generate, parse and render the PDF; project/runtime
dependencies were not changed. Markdown is the editable source; diagnostic render scripts/previews stay
under ignored artifacts/. Existing public dashboard image was reused, without credentials/private data.
Next step: review/share the PDF and module reference; hosted account-owner acceptance gates remain as
documented in DEMONSTRATION_STATUS.md and the cloud runbook.

## Autonomous completion verification and release (2026-11-14)

Started from clean tracked main/origin at 1ded27b. The user explicitly authorized finishing existing work,
tests, necessary fixes, documentation, commit/push and deployments where authenticated integrations permit.
No new phase, authentication bypass, privilege broadening, historical rewrite or production record mutation.

Full initial test run: 723 passed/13 skipped in 60.24s. Located the existing project MongoDB container on
loopback 27017 without affecting unrelated API/dashboard containers on 8000/8501. Dedicated real integration
run: 12 passed in 12.92s against disposable random test databases. Final complete suite with the dedicated
local test URI: **735 passed, 1 skipped in 93.79s**, 2468 existing mongomock UTC warnings. The sole skip is
the opt-in live investigation provider smoke test; neither model nor API key is configured. No skipped test
is counted as passing. JUnit evidence: ignored artifacts/final-release-tests.xml.

Broad Mypy found two actual gaps outside the old twelve-module scope: generated raw record dictionaries
passed directly to Dataset's typed constructor, and `_` assigned incompatible Dataset/dict values in the
evidence generator. Fixed with Dataset.model_validate and selecting generate(...)[0] respectively. Values,
engineering validation and public sample hashes remain unchanged and full regressions pass. Expanded the
existing CI type step to `python -m mypy --explicit-package-bases app dashboard scripts`.
Final **39 source files pass Mypy**, whole-source Ruff passes, pip check reports no broken requirements,
workflow YAML parses and git diff --check passes. Removed the untracked, generated tempCodeRunnerFile.py
fragment after verifying it duplicated reviewer code and contained invalid indentation; no tracked file deleted.

Public live HTTPS checks, performed without credentials: backend /health, /ready, /public/samples and
/openapi.json all returned 200. Anonymous /jobs, /review/me and a non-approving promotion request against a
nonexistent acceptance identifier returned 401. Promotion OpenAPI advertises HTTPBearer. Frontend returned
200; headless isolated Edge screenshot was inspected and confirms the rendered public synthetic dashboard.
Screenshot published as docs/images/hosted-public-demo.png, with no credentials/private data/browser profile.
Raw safe endpoint evidence stays ignored under artifacts/hosted-completion-evidence.json. Initial browser DOM
visibility polling did not recognize the rendered app; retained false flags plus explicit screenshot visual
review annotation, rather than claiming passing automated DOM assertions.

Confirmed hosted blocker: the rendered sidebar says reviewer login is not configured. No Streamlit/Auth0/
Render authenticated control-plane integration, Render API credential, reviewer login credential or LLM key
was available in this execution. Existing production startup/readiness succeeds, but real hosted Auth0 login,
reviewer grant/decision workflow and deployed source revision cannot be certified through public probes.
The exact single configuration handoff is in docs/DEMONSTRATION_STATUS.md: update protected Community Cloud
secrets and matching Auth0 callback/client/API, verify issuer/subject grant and execute hosted acceptance.
Render auto-deploy remains off by design; manually deploy the verified pushed revision if required. No
pretended deployment, automatic account creation or unsafe secret retrieval was attempted. Existing cookie
Secure/HSTS and upstream callback logging limitations, backups and operational gates remain disclosed.

Exact tracked release changes: app/data.py, scripts/build_evidence.py, .github/workflows/ci.yml, README.md,
PROJECT_PROGRESS.md, docs/CLOUD_DEPLOYMENT_RUNBOOK.md, new docs/DEMONSTRATION_STATUS.md and new
docs/images/hosted-public-demo.png. Source changes are two validation/typing corrections plus expanded CI;
documentation distinguishes live public acceptance, local reviewer tests and unavailable hosted reviewer/live
provider verification. Public portfolio demonstration is usable; full hosted reviewer/live-AI acceptance is
still blocked on account-owner settings. Commit/push/remote CI results are reported after release execution.

## Final hosted deployment readiness audit (2026-11-14)

Audited committed checkpoint `a9e42d0`, preserving unrelated untracked app/tempCodeRunnerFile.py. No new
phase, deployment, cloud account operation, permission change, live provider call, commit or push.

Verified locally: Streamlit secret-first API URL loading, auth.auth0-derived identity settings with unchanged
shared OIDC validation, installed Streamlit/Authlib authorization-code audience/PKCE S256/state/nonce behavior,
access-only token forwarding, backend fixed RS256/JWKS/issuer/audience/expiry/azp/scope enforcement, fresh
reviewer grants/revocation, server-side private-route protection/actor attribution, public packaged browsing
without credentials/backend/database, account-switch/expiry/logout private-state clearing, execution limits,
review decisions and persistent-history behavior through mocked HTTP/MongoDB. Installed locked versions:
Streamlit 1.67.0, Authlib 1.9.5, PyJWT 2.15.1, FastAPI 0.162.0 and httpx 0.28.1.

Actual defect: dashboard Audit Reports rendered str(httpx exception) on export failure, potentially exposing
transport/provider details. Added a synthetic secret-bearing TransportError regression: before fix **1 failed,
10 deselected in 4.14s**. Replaced only that error display with a fixed generic message; no authorization or
engineering logic changed. Full relevant selection then passed with the new regression.

Exact files changed: dashboard/streamlit_app.py, tests/unit/test_dashboard.py,
docs/CLOUD_DEPLOYMENT_RUNBOOK.md, PROJECT_PROGRESS.md. No other source/config/dependency changes.

Verification commands/results:

- `python -m pytest tests/unit/test_reviewer_login.py tests/unit/test_oidc_auth.py tests/unit/test_startup_diagnostics.py tests/unit/test_public_samples.py tests/unit/test_review_identity.py tests/unit/test_security_boundaries.py tests/unit/test_execution_media_types.py tests/unit/test_promotion_authorization.py tests/unit/test_investigation_api.py tests/unit/test_investigation_review.py tests/unit/test_investigation_workspace.py tests/unit/test_dashboard.py tests/unit/test_reviewer_provisioning.py tests/unit/test_atlas_roles.py -q --basetemp=artifacts/final-hosted-readiness -p no:cacheprovider`:
  **329 passed in 40.15s**, 2468 existing mongomock UTC deprecation warnings.
- `python -m pytest tests/integration/test_mongodb.py -q --basetemp=artifacts/hosted-audit-integration -p no:cacheprovider`:
  **12 skipped in 0.96s**, dedicated AUTOPLM_TEST_MONGODB_URI unavailable. No Atlas/runtime URI substituted.
- `python -m pip check`: **No broken requirements found**.
- `python -m ruff check app dashboard tests scripts --exclude app/tempCodeRunnerFile.py`: **All checks passed**
  after wrapping the new error-message line. Excluded only the pre-existing unrelated user file.
- `python -m mypy --explicit-package-bases app/api.py app/repository.py app/review_auth.py app/oidc_auth.py app/security_store.py app/execution_security.py app/startup_diagnostics.py dashboard/streamlit_app.py dashboard/reviewer_login.py dashboard/investigation_workspace.py tests/unit/test_dashboard.py`:
  **Success, no issues in 11 files**. `git diff --check` passed.

Remaining acceptance/security gates: actual deployed revision/API connectivity, initialized Atlas metadata and
effective runtime/operator privileges, real Auth0 code exchange/claims, browser TLS/cookies/HSTS and logout,
quota/cold-start behavior, backup/restore, monitoring and upstream SDK error-log redaction. Auth0's selected
API token profile must include azp (default Auth0 profile, not RFC 9068's replacement client_id claim).
Installed Streamlit signs identity/token cookies with HttpOnly and SameSite=Lax but omits Secure, verified
from its local source. This is not proof of unsafe hosted HTTP transport, but requires actual HTTPS/HSTS
acceptance or an upstream/platform remedy if explicit Secure is mandatory. Its callback error path also logs
exception tracebacks; application-only tests cannot certify upstream secret redaction. No framework patched.

Manual next steps: apply the existing Streamlit secrets template with production mode, actual HTTPS Render
origin, exact callback, strong cookie secret, confidential client and audience/scope/PKCE settings; match the
three backend OIDC environment values; select compatible Auth0 RS256 profile/<=3600s access lifetime and
exact callback/origin/logout allowlists. Confirm ready/startup security checks and approved issuer/subject grant,
then exercise login, positive/negative authorization, synthetic investigation and separate ACCEPT/REJECT
reports, history, revocation, expiry, logout/account switching and browser cookie/log checks. Hosted readiness
is **conditional, not certified** by the local passing tests.

## Final Streamlit Cloud configuration integration (2026-11-14)

Implemented explicit protected-secrets loading for AUTOPLM_API_URL, with precedence Streamlit secret ->
existing process environment -> http://localhost:8000. Missing secrets retain local development behavior.
Invalid schemes/hosts/ports, embedded credentials, query strings/fragments and non-loopback plaintext HTTP
are rejected. Invalid backend configuration disables reviewer login while preserving public browsing; the
warning never includes the configured value.

Hosted OIDC validation now derives issuer from auth.auth0.server_metadata_url's exact discovery suffix,
audience from auth.auth0.authorize_params.audience, and client ID from auth.auth0.client_id. It no longer
depends on duplicate frontend AUTOPLM_OIDC_* environment values or mutates the process environment.
OIDCConfig.from_values contains the existing validation expression unchanged; from_environment delegates
to it with the same backend environment values. Backend JWT checks, production startup requirements,
MongoDB permissions and authorization semantics are unchanged. Callback/HTTPS, cookie >=32 characters,
access-only exposure, confidential client secret, autoplm:access scope and S256 requirements remain enforced.
Backend issuer/audience/client settings must still match the frontend Auth0 application/API configuration.

Exact files: dashboard/streamlit_app.py, dashboard/reviewer_login.py, app/oidc_auth.py,
tests/unit/test_reviewer_login.py, .streamlit/secrets.example.toml, docs/CLOUD_DEPLOYMENT_RUNBOOK.md,
PROJECT_PROGRESS.md. Updated example/runbook remove the duplicate frontend OIDC environment requirement;
the backend's required environment configuration remains documented and unchanged. Existing unrelated
app/tempCodeRunnerFile.py is preserved. No credentials displayed, provider calls, deployment, commit or push.

Verification: **79 passed in 7.92s**, including 27 new configuration cases, using
`python -m pytest tests/unit/test_reviewer_login.py tests/unit/test_oidc_auth.py tests/unit/test_startup_diagnostics.py -q --basetemp=artifacts/streamlit-cloud-settings -p no:cacheprovider`.
Coverage includes secret precedence/local fallback, missing or conflicting frontend environment values,
invalid URLs/issuer/client settings, required audience/scope/PKCE, public UI with Cloud secrets, invalid URL
fail-closed behavior and existing token forwarding/logout/account switching/backend JWT/startup regressions.
866 warnings are existing mongomock UTC deprecations. Ruff passed for the four affected Python files;
`python -m mypy --explicit-package-bases dashboard/streamlit_app.py dashboard/reviewer_login.py app/oidc_auth.py tests/unit/test_reviewer_login.py`
passed (four files). `git diff --check` passed (informational LF/CRLF warnings only); the updated example
TOML parsed successfully with access-only token exposure and S256 settings intact.
No real Auth0/Community Cloud/browser acceptance was performed. Next manual step: enter the updated
Streamlit secrets template with actual protected values and verify hosted login/API-audience token acquisition
and reviewer authorization; successful mocked integration does not establish hosted acceptance.

## Structured production startup diagnostics (2026-11-14)

Implemented constant stage and exception-class ERROR diagnostics using existing `autoplm.security` logger.
Both rendered messages and structured LogRecord fields identify environment validation, OIDC configuration,
discovery/JWKS, secure MongoDB URI, connectivity, repository index construction, shared policy, security
indexes/locks and startup quota failures. No exception text/details, tracebacks, URLs, tokens or configuration
values are logged. Lifespan retains the exact generic RuntimeError and fails closed. No initialization,
authorization, engineering rules or required checks were added/removed. Existing index and quota operations
remain unchanged. Underlying Render configuration failure is not established without the new hosted logs.

Files: created `app/startup_diagnostics.py` and `tests/unit/test_startup_diagnostics.py`; modified
`app/api.py`, `app/oidc_auth.py`, `app/security_store.py`, `app/repository.py`,
`docs/CLOUD_DEPLOYMENT_RUNBOOK.md` and `PROJECT_PROGRESS.md`. Repository.connect receives only stage
wrappers to distinguish connectivity from its existing constructor indexes. Pre-existing untracked
`app/tempCodeRunnerFile.py` is preserved. No commit, push, deployment, provider or live database call.

Verification: 12 new startup cases plus relevant OIDC/provisioning/role regressions: **63 passed in 4.32s**
using `python -m pytest tests/unit/test_startup_diagnostics.py tests/unit/test_oidc_auth.py tests/unit/test_reviewer_provisioning.py tests/unit/test_atlas_roles.py -q --basetemp=artifacts/startup-diagnostics -p no:cacheprovider`.
Each failed stage blocks TestClient startup with the unchanged generic error and exactly one diagnostic;
tests assert structured fields, no secret-bearing exception messages/log attributes/tracebacks, and valid
startup without invoking initialize. Existing mongomock UTC deprecations produced 762 warnings. Ruff on
the six affected Python files passed. `python -m mypy --explicit-package-bases app/startup_diagnostics.py
app/api.py app/oidc_auth.py app/security_store.py app/repository.py tests/unit/test_startup_diagnostics.py`
passed (six source files). `git diff --check` passed with an informational LF/CRLF warning only.
Next: inspect Render's startup_failed stage/class event, then correct that configuration/permission through
the existing approved workflow. This change supplies diagnosis; it does not prove hosted startup success.

## Operator initialization diagnostics and insert-only policy alignment (2026-11-14)

**Status: hidden-error diagnostics fixed and local regression checks passed; original configured Atlas
initialization failure remains unverified.** Started at `8e2cc67` with existing modifications to
`app/security_store.py` and `config/atlas/operator-role.json`; preserved both and the unrelated untracked
`app/tempCodeRunnerFile.py`. Atlas user/role creation, successful runtime connection, denied runtime grant/
policy updates and 23 boundary-test passes were reported by the user, not repeated as live evidence here.

### Actual diagnosis and scope

- The provisioning CLI validates OIDC before constructing MongoClient. This Codex process had **none** of
  AUTOPLM_PROVISIONING_MONGODB_URI, MONGODB_DATABASE or the three AUTOPLM_OIDC settings. Executing the CLI
  reproduced ValueError from `app/oidc_auth.py:48` before any MongoDB call. Missing settings are reported by
  name only; no secrets were accessed through files, parent processes or registry retrieval.
- This is the exact failure reproduced here, not proof of the error in a separately configured PowerShell
  process. No live Atlas initialization, permission check or successful operator operation is claimed.
- The previous catch-all discarded all useful exception metadata. `scripts/manage_reviewers.py` now provides
  safe category, numeric code, allowlisted repository-relative source location and missing-setting names,
  with a nonzero exit. It does not print exception text/details, credentials, MongoDB command documents,
  source-line text or absolute paths. Code 13 identifies permission denial, 18 authentication and HTTP 429
  quota exhaustion; config/policy/index checks remain fail-closed. No automatic retry or permission expansion.
- Compared every current initialization/startup call with the operator JSON: 18 repository index namespaces,
  two security indexes, policy INSERT/FIND, lock UPDATE/INSERT/FIND, grant FIND/LIST_INDEXES, quota
  FIND/UPDATE/INSERT/LIST_INDEXES and audit INSERT are covered. No missing privilege is demonstrated by the
  checked-in payload. Actual Atlas effective assignments/configuration cannot be inferred from that payload.
- Retained existing insert_one policy creation and DuplicateKeyError preservation, and the existing removal
  of policy UPDATE from operator JSON. Corrected the role regression expectation and stale runbook matrix.
  Neither identity is granted policy UPDATE, audit UPDATE/REMOVE or broad readWrite. Initialization preserves
  incompatible policies for rejection and existing held lock owners, rather than overwriting them.

### Exact working-tree inventory

- `app/security_store.py`: retained user's existing insert-only initialization/formatting edits; no new edits
  made to this file in this task.
- `config/atlas/operator-role.json`: retained user's removal of security_policy UPDATE; no new edits made.
- `scripts/manage_reviewers.py`: sanitized failure_diagnostic and reusable CLI run wrapper.
- `tests/unit/test_atlas_roles.py`: operator policy expectation reduced to FIND/INSERT.
- `tests/unit/test_reviewer_provisioning.py` (new): diagnostic redaction/categories/nonzero exit, missing-env
  failure before database construction, insert-only/idempotent initialization, lock preservation and mismatch
  rejection. Mongomock write-concern support is patched only in tests; production durability is unchanged.
- `docs/CLOUD_DEPLOYMENT_RUNBOOK.md`: aligned permission matrix and source references, safe failure
  interpretation, actual local diagnosis, protected same-shell invocation and unresolved Atlas acceptance gate.
- `PROJECT_PROGRESS.md`: this checkpoint. Unrelated tempCodeRunnerFile preserved; no README/auth/engineering/
  runtime-role/dependency/history modifications, deployments, commits or pushes.

### Actual verification

- `.venv/Scripts/python.exe -m pytest tests/unit/test_reviewer_provisioning.py tests/unit/test_atlas_roles.py -q --basetemp=artifacts/provisioning-verified -p no:cacheprovider`:
  **16 passed in 0.57s**, 13 mongomock UTC deprecation warnings. No real database/provider access.
- Ruff on scripts/manage_reviewers.py, app/security_store.py and the two test files: **All checks passed**.
- `python -m mypy --explicit-package-bases` on those four files: **Success, no issues**. Explicit package bases
  avoid duplicate module naming for the existing namespace scripts package when tests import the CLI.
- `git diff --check`: passed, with informational LF/CRLF warnings only.
- Initial new-test run found mongomock's unsupported write_concern option, corrected only in test setup.
  Initial lint/type findings were corrected; final checks above passed. The already reported 23 security
  boundary tests were not rerun, and no full suite or live Atlas mutation was performed.

### Remaining gate and manual next step

Run the updated initialize command from the protected operator PowerShell process that actually contains all
five settings (MONGODB_DATABASE=autoplm_twin). A sibling/new terminal does not acquire settings assigned in
another running shell. Never echo/paste values; use the safe category/code/location if it still fails. Compare
code-13 operation with the intended effective role and cluster restrictions; do not grant broad privileges.
Preserve any partial initialization and all history. Hosted initialization success, effective Atlas permissions,
real Auth0/Streamlit acceptance, backup/restore and other previously documented deployment gates remain open.
No deployment, commit or push performed.

## Final MongoDB least-privilege preparation (2026-11-14)

**Status: exact collection-scoped Atlas role payloads and manual instructions prepared; server enforcement
not yet verified on Atlas or an authenticated MongoDB server.** Started from `5ee655e` on main. Preserved
the existing untracked `app/tempCodeRunnerFile.py` without reading or modifying it. No external users,
roles or deployments were created; no historical data, application logic, credentials, commit or push changed.

### Exact files created/modified

- Created `config/atlas/runtime-role.json`: Atlas API custom-role request for `autoplm_runtime`, scoped to
  explicit collections in `autoplm_twin`, with no inherited roles or database/cluster wildcard resources.
- Created `config/atlas/operator-role.json`: separate `autoplm_operator` custom-role request, with security
  initialization/grant/revoke/recovery permissions and constructor indexes, without engineering data writes.
- Created `tests/unit/test_atlas_roles.py`: six offline cases validating Atlas payload shape/action allowlist,
  exact permission matrices, protected security/audit namespaces, real Repository constructor index calls,
  and AST-derived runtime database-operation coverage including upserts and atomic decisions.
- Updated `docs/CLOUD_DEPLOYMENT_RUNBOOK.md`: exact matrix and source trace, links to both payloads,
  Atlas UI/API format distinction, manual role/user/cluster-scope setup, credential/environment separation,
  denial/positive acceptance procedure and limits of collection-level permissions.
- Updated `PROJECT_PROGRESS.md`: this checkpoint. No README, production code, dependency, CI or auth changes.

### Verified permission decisions

- Database is explicitly `autoplm_twin`. Atlas payloads use verified action names FIND, INSERT, UPDATE,
  CREATE_INDEX and LIST_INDEXES with exact non-cluster resources. No REMOVE, DROP, bypass, admin, backup,
  restore, user management, built-in inherited role or database-wide readWrite grant is included.
- Runtime engineering privileges follow actual calls: validation_results INSERT only; simulation_runs
  FIND/INSERT; other mutable engineering collections FIND/INSERT/UPDATE (including insert permission for
  upserts). Source `$setOnInsert` still requires UPDATE/INSERT, not just INSERT.
- Runtime grants FIND/LIST_INDEXES only; policy FIND only; quotas FIND/INSERT/UPDATE/LIST_INDEXES; locks
  FIND/INSERT/UPDATE. TTL cleanup needs no runtime REMOVE. Atomic findOneAndUpdate needs FIND/UPDATE and
  INSERT only when upserting. Report decisions are non-upsert updates.
- Runtime audit permissions FIND/INSERT plus required constructor CREATE_INDEX; operator audit INSERT
  plus CREATE_INDEX. Neither role can update/delete audit documents. Runtime needs 18 constructor index
  namespaces; operator needs those plus grants/quotas (20). Precreated indexes do not eliminate these calls.
- Operator initialization invokes startup, including policy/grant/lock reads and a quota upsert; these are
  included. Operator has no engineering document read/write, and no backup/restore or Atlas account-admin
  authority. No explicit createCollection/listCollections command exists in these paths, so speculative
  CREATE_COLLECTION/LIST_COLLECTIONS privileges were not added.
- Verified the Atlas role request format/action list and MongoDB upsert/findAndModify/index action semantics
  against official MongoDB documentation, linked from the runbook. No control-plane API request was made.

### Actual verification and limitations

- `.venv/Scripts/python.exe -m pytest tests/unit/test_atlas_roles.py -q --basetemp=artifacts/atlas-role-tests-final -p no:cacheprovider`:
  **6 passed in 0.16s**. The initial run also passed (6 in 0.17s); final rerun followed test type annotations.
- `.venv/Scripts/python.exe -m ruff check tests/unit/test_atlas_roles.py`: **All checks passed**.
- Standard scoped Mypy on the test, repository, security store and provisioning script passed (four files).
  Optional stronger `--check-untyped-defs` over those four files found one pre-existing issue:
  `app/repository.py:48` needs a type annotation for the untyped method's MongoClient variable. This is not
  a role/payload error; production source was deliberately left unchanged. Final test-only
  `python -m mypy --check-untyped-defs tests/unit/test_atlas_roles.py` passed (one file).
- `git diff --check` passed; Git emitted only its informational LF-to-CRLF working-copy warning. Both JSON
  payloads parse and are linked from the runbook. A redundant one-line JSON summary command had a shell
  quoting error; corrected with native PowerShell parsing, without modifying configuration or application code.
- No full regression suite or real database/provisioning command was run: production behavior is unchanged;
  offline role checks cannot establish actual Atlas enforcement. Scoped authenticated acceptance remains a
  release gate, including fresh migration/promotion/review/grant/revoke/recovery and denied audit/grant/policy/
  cross-database operations. Broader deployment and recovery blockers from the preceding checkpoint remain.
- Collection-level UPDATE cannot enforce particular fields, immutable source documents or append-only
  embedded histories; CREATE_INDEX cannot be restricted to known index names. These residual capabilities
  are required by existing operations, not permission to bypass application safeguards. Operator secrets
  remain privileged and separate from the API; independent audit retention is still required.

**Next manual step:** an authorized Atlas administrator creates the two custom roles from the reviewed files,
then two distinct SCRAM users with only their respective custom role and intended-cluster restriction.
Configure runtime MONGODB_URI only in Render and operator AUTOPLM_PROVISIONING_MONGODB_URI only on the
protected operator host; both use MONGODB_DATABASE=autoplm_twin. Do not add blanket readWrite or combine
roles. After separate approval, initialize security controls and run isolated authenticated acceptance before
enabling hosted reviewer access. No commit or push performed.

## Consolidated cloud deployment preparation (2026-11-13)

**Status: repository configuration and runbook prepared and locally checked; not deployed or cleared for production.**
Started from clean `main` at `b804691`. The user reports GitHub Actions passed for that checkpoint; the
previous section's pending-CI wording describes the earlier implementation checkpoint. This task did not
query external account deployments, create services, run live LLMs, modify database history, commit or push.

### Exact tracked/new file inventory

- Created `.python-version`: `3.13`, compatible with the existing >=3.11 project requirement and Python 3.13
  CI. Render selects the available 3.13 patch; Community Cloud must also select 3.13 in Advanced settings.
- Created `render.yaml`: native Free Python web service, main branch, one instance/worker, locked/editable
  requirements build, `/health`, production environment and disabled LLMs. Correct import target is
  `app.api:app`; bare `app.api` in the requested example would omit the FastAPI attribute. Required Atlas/OIDC
  values are `sync: false`, with no embedded credentials. Automatic code deploys are off; initial application
  of a Blueprint still deploys and is not authorized by this preparation task.
- Created `docs/CLOUD_DEPLOYMENT_RUNBOOK.md`: manual account setup/deployment order, exact backend and
  Streamlit settings, Auth0 callback/access-token configuration, all 22 collection names and required indexes,
  runtime/operator separation, reviewer initialization/grant/revoke, restricted networking, health/acceptance,
  troubleshooting, backup/restore, rollback and security checklist with official operational references.
- Updated `docs/PRODUCTION_READINESS.md`: linked consolidated runbook, recorded prepared configuration,
  current user-reported CI status, paid-preview M0 backup distinction and remaining hosted security gates.
- Updated `README.md`: public deployment-preparation summary and links, correct runtime/entry point,
  unchanged public/private boundary, current user-reported CI status and outstanding release limitations.
- No application, test, authentication, execution-security, engineering, lock, dependency or CI files changed.
  Local diagnostics/schema are retained only under ignored `artifacts/`, not deployment source files.

### Verification actually executed

- Downloaded Render's official `https://render.com/schema/render.yaml.json`; local JSON Schema 2020-12
  validation passed, including native runtime/free plan/one instance/start and build commands/health path,
  disabled automatic deploys, production/LLM settings and five externally supplied configuration fields.
  This is local schema validation, not an authenticated Render platform deployment/validation.
- Existing isolated installed environment: Python **3.13.3**, `python -m pip check` -> **No broken requirements
  found**. Checked **94 locked distribution versions** and each installed Requires-Python constraint against
  that interpreter. Requirements/lock/pyproject were unchanged; no installation or dependency resolution run
  was repeated. A fresh Render Linux install/latest 3.13 patch remains hosted acceptance work.
- Ran the ignored harness from outside the checkout (`C:\Users\KIIT\AppData\Local\Temp`) using the existing
  isolated editable installation with `python -I`: app/dashboard/public/vehicle imports, Uvicorn
  `app.api:app` resolution, CSS/vehicle HTML availability and both packaged sample hashes passed.
- **7 local TestClient API checks passed** with MongoDB access forbidden: `/health` and public catalog 200,
  both samples 200, unknown sample 404, unauthenticated private jobs 401, forged-actor unauthenticated promotion
  401. Production startup without security settings remained blocked before any provider call.
- Streamlit AppTest public startup passed with no reviewer auth secrets and backend/database access forbidden.
  Example secrets TOML parsing and documentation/configuration key/link assertions passed. Initial harness run
  failed because clearing all environment variables removed Windows home-directory settings; corrected the
  diagnostic harness (not application code) and the complete rerun passed. Bare-mode Streamlit warnings were
  informational. No real browser, Auth0, Atlas or hosted service acceptance was performed.
- Commands: `artifacts/dashboard-editable-check-2e89f757/venv/Scripts/python.exe -m pip check`;
  the same interpreter with `-I C:\Users\KIIT\Desktop\AutoPLM Twin\artifacts\verify_cloud_preparation.py`
  from the external directory; `git diff --check` (passed). No full unit/MongoDB suite, Ruff or Mypy rerun was
  needed for configuration/documentation-only changes; the prior code-check results remain historical.

### Outstanding blockers and next step

Manual account/region setup, real Auth0 client/API/callback/token acceptance, Atlas runtime custom-role and
network allowlist verification, protected operator initialization and reviewer provisioning remain required.
Do not put operator credentials in Render or MongoDB credentials in Streamlit. The startup interlock remains
unchanged and must not be bypassed to make an initial Render attempt healthy. M0 managed backups are paid
private-preview functionality, not a free guarantee; operator-managed encrypted offsite backups, scheduling,
retention and isolated restore/grant-history reconciliation must be operated and tested. Edge flood controls,
monitoring/alerts, cold starts/capacity and browser/session acceptance remain unverified. Preserve/exclude
historical forged job `1159cf031e93874f8a12c0a1`; never rewrite its actor or audit history.

**Next recommended task:** review this configuration/runbook and approve external provisioning separately;
then follow its Auth0 -> Atlas/operator initialization -> Render -> Streamlit -> hosted acceptance sequence.
No deployment, commit or push has occurred in this task.

## Production request-body security hardening and CI verification (2026-11-13)

**Status: implemented and locally verified. Revised remote CI and hosted deployment acceptance remain pending.**
Started from clean main at b646f68. No dependencies, authentication architecture, engineering migration/twin/
LangGraph rules, historical records, deployment, commit or push were changed by this phase.

### Root cause and resolution

- The production execution guard inspected a body only when its header began with literal application/json.
  FastAPI's MIME parser also accepts case variants and vendor application/*+json. A signed, authorized
  reviewer could therefore skip body-based production limits and LLM-disable/budget selection. JWT/reviewer
  authorization itself was not bypassed.
- Reproduced with new tests before editing production code: `-m pytest tests/unit/test_execution_media_types.py -q -k llm_disabled --basetemp=artifacts/media_type_before_fix -p no:cacheprovider --disable-warnings` reported **6 failed, 2 passed, 37 deselected**. Mocked migration/investigation handlers established the bypass without real LLM calls.
- The guard now uses email.message.Message, the same MIME parsing approach used by the installed FastAPI.
  It recognizes application/json, case variants, vendor +json and parameters. Body inspection uses cached
  Request.body/json access; it does not consume an unreplayable stream or alter downstream fields.
- Empty query-driven repair bodies remain supported, including with JSON media-type headers. Query mapper
  handling, disabled-LLM checks, existing caps, durable execution/LLM quotas and lock enforcement are retained.
  Nonempty missing-header JSON is inspected conservatively; FastAPI keeps its own endpoint acceptance rules.
  Malformed inspected JSON returns sanitized 422. Local development bypass behavior and reviewer dependencies
  are unchanged; no provider configuration, auth claim rules or service interfaces were weakened.

### New regression coverage

`tests/unit/test_execution_media_types.py` adds **53 cases** using existing generated data, service fixtures
and locally signed OIDC test tokens. Variants are application/json, Application/JSON, application/vendor+json
and Application/Vendor+JSON with UTF-8 parameters. Cases cover disabled LLM migration/investigation, fleet/tick/
step/upload caps, execution and enabled-LLM quota enforcement with Retry-After, exact downstream body preservation,
empty offline/LLM query repairs, malformed JSON, anonymous 401 and non-reviewer 403. Quota-clock freezing is
limited to the test quota module so UTC window rollover cannot make budget tests flaky. No live provider is used.

### CI changes

Modified the existing checks job only (Ubuntu 22.04, Python 3.13):

- Install using `python -m pip install -r requirements.txt` and run pip check, replacing unlocked .[dev] installation.
- Verify installed app/dashboard and component modules/assets/public snapshots from RUNNER_TEMP under -I;
  execute public Streamlit startup with HTTP requests forbidden. The existing editable install supplies package
  discovery; no sys.path workaround is introduced. Sixty seconds is reserved for this installed cold-start smoke.
- Extend Mypy from four engineering modules to twelve modules, adding API/repository/review_auth/oidc_auth/
  security_store/execution_security plus reviewer_login/investigation_workspace.
- Retain existing full Ruff, whole-unit, real MongoDB integration, benchmark and diagnostic artifact steps.
  New media-type tests are discovered by the existing unit step; no duplicate regression job was added.

### Exact changed-file inventory

- `app/execution_security.py`
- `tests/unit/test_execution_media_types.py` (new)
- `.github/workflows/ci.yml`
- `README.md`
- `docs/PRODUCTION_READINESS.md`
- `PROJECT_PROGRESS.md`

No other tracked files were modified. Corrected the readiness route table's stale claim that production quotas
remain unimplemented, and clarified that permissions come from MongoDB grants rather than token role claims.

### Actual local verification

Commands use .\.venv\Scripts\python.exe unless the isolated installed environment is noted.

- Initial focused post-fix run: `-m pytest tests/unit/test_execution_media_types.py -q --basetemp=artifacts/media_type_fixed -p no:cacheprovider --disable-warnings` - **45 passed in 1.35s**, before eight additional authorization cases were added.
- Complete unit suite: `-m pytest tests/unit -q --basetemp=artifacts/json_media_hardening_unit -p no:cacheprovider --disable-warnings` - **667 passed in 49.22s**, including all **53 new cases**. 2,267 warnings are upstream mongomock TTL datetime.utcnow deprecations; warning display was shortened, not test failures ignored.
- Ruff: `-m ruff check app dashboard tests scripts` - **passed**.
- Expanded CI Mypy command: `-m mypy app/models.py app/mapping.py app/resolution.py app/source_adapters.py app/api.py app/repository.py app/review_auth.py app/oidc_auth.py app/security_store.py app/execution_security.py dashboard/reviewer_login.py dashboard/investigation_workspace.py` - **passed, 12 source files**.
- Workflow YAML parsed successfully; one existing checks job retained; embedded Python smoke code compiled.
- Extracted the exact CI smoke Python to ignored artifacts/json-media-ci-smoke.py and executed with the existing isolated locked editable-install interpreter using -I from an OS temporary directory outside the checkout. **Imports, CSS/HTML assets, public artifacts and public AppTest startup passed; Python exit code 0**. Bare component-registration warnings were captured in an ignored log. No backend HTTP or MongoDB call was needed.
- The original PowerShell stderr wrapper returned an error status despite the smoke success message; rerunning through subprocess with captured output confirmed the actual Python result was 0. No smoke assertion or timeout was relaxed.
- `git diff --check` - **passed** on the final patch.
- No packages installed in this phase. Existing MongoDB integration steps remain in CI; no new real-MongoDB execution is claimed for this parser-only change.

### Remaining blockers and next recommended task

The changed workflow has not run on GitHub/Linux because no commit/push is authorized. Next, run that workflow
at the next approved publication checkpoint and inspect the locked Linux install, installed package smoke,
full regressions and MongoDB evidence. Then perform actual Auth0/Atlas/free-host acceptance with protected secrets,
least-privilege runtime/operator identities, safe baseline selection, TLS/network controls, cold-start/capacity,
lock recovery, logging/alerts and backup restoration. No hosted login, production permission or deployment success
is claimed by local tests. Preserve the historical forged approval as evidence; exclude it from authorized
production baseline import rather than rewriting identities. This task ends at this hardening checkpoint.


## Editable installation verification - Streamlit Community Cloud (2026-11-13)

**Status: local editable installation and outside-checkout import/UI verification passed. Ready for a fresh
Community Cloud dependency installation; actual hosted rebuild/result is unverified.** On resume, HEAD was
`ac86cb8` (`fix: use editable install for Streamlit deployment`) and the working tree was clean. The requested
requirements change was already present; this verification did not create a commit or push anything.

### Confirmed configuration and scope

`requirements.txt` contains exactly:

```text
-r requirements-lock.txt
-e .
```

Existing setuptools discovery includes app* and dashboard*. The tracked dashboard/__init__.py is valid;
CSS and vehicle HTML package-data rules remain intact. No changes to package discovery, imports, dependency
versions, authentication, OIDC, MongoDB security or engineering logic were necessary during this resume.
No sys.path or PYTHONPATH workaround was introduced.

### Clean installation and requested imports

- Completed the fresh isolated venv installation prepared before the usage interruption at
  `artifacts/dashboard-editable-check-2e89f757/venv` (Python 3.13.3, system site-packages disabled).
  `pip install -r requirements.txt --no-compile` consumed the unchanged locked dependencies and explicitly
  built/installed the editable project from requirements line 2. Build/runtime downloads needed approved
  network access; no dependencies or metadata in the normal development environment were changed.
- Then, from an OS temporary working directory outside the repository, ran the fresh interpreter with
  `-m pip install --no-deps --editable "C:\Users\KIIT\Desktop\AutoPLM Twin"`. This verified the actual
  checkout's editable installation independently of the working directory. Existing dependencies were retained.
- Ran an isolated (`-I`) import/asset/UI smoke script from that same external directory. Distribution
  direct_url.json reports editable=true and the actual checkout URL; all imports resolve to the intended
  checkout through the installed editable mapping, not a temporary manual search-path change.
- Explicitly imported app, dashboard, dashboard.streamlit_app and dashboard.public_workspace successfully.
  Also imported investigation_workspace, reviewer_login, vehicle and vehicle_workspace: eight checked imports.
- Dashboard theme.css and vehicle_component/index.html were accessible; both public sample artifacts loaded
  and validated. Executed the public entry point through AppTest twice, including revision-drift sample
  selection, with backend HTTP requests forbidden. Bare entry-point import emits expected Streamlit
  missing-ScriptRunContext warnings outside its runner; no import exception occurred.
- Fresh-environment `pip check`: **No broken requirements found**. Isolated verification scripts/logs remain
  under ignored artifacts; no tracked application diagnostic helper was added.

### Tests and static checks in the isolated environment

- `-m pytest tests/unit/test_dashboard.py tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_reviewer_login.py -q --basetemp=artifacts/dashboard_editable_resume_final -p no:cacheprovider --disable-warnings`: **88 passed in 15.88s**, 91 upstream mongomock deprecation warnings. The initial fresh-environment run had 87 passes and one 15-second AppTest timeout on the first Overview render; the unchanged full selection passed on rerun after imports warmed. No timeout or production/test behavior was weakened.
- Ruff on dashboard and those four test files: **passed**.
- Scoped Mypy on streamlit_app, public_workspace, investigation_workspace, reviewer_login, vehicle and vehicle_workspace: **passed, six modules**.
- `git diff --check`: **passed**.

### Changed files and remaining Cloud verification

Only **PROJECT_PROGRESS.md** changed during this resume. requirements.txt already contained the editable
fix in the existing commit; pyproject.toml and all application/test/security files were left unchanged.

Streamlit documents that dependency-file changes trigger dependency resolution/full redeployment when the
updated GitHub revision is consumed: [Community Cloud app updates](https://docs.streamlit.io/deploy/streamlit-community-cloud/manage-your-app).
The watched root requirements.txt change is already recorded in ac86cb8. Confirm the Cloud app builds that
revision/branch, reads this root dependency file and logs the editable installation before checking startup.
This session did not trigger a remote build or claim a successful Linux/Community Cloud deployment; a fresh
hosted dependency installation and its logs remain the final external verification. No deployment, commit,
push, historical audit edit or engineering-data change was performed.


## Streamlit Community Cloud dashboard packaging fix (2026-11-13)

**Status: packaging fix implemented and verified with a fresh isolated installation.** Initial working
tree was clean. No authentication, authorization, OIDC, MongoDB security or engineering logic was changed.

### Cause and minimum fix

- `requirements.txt` installs the project using `.`. Setuptools discovery included only `app*`, so installed
  distributions omitted dashboard even though repository-based tests/imports could see it.
- Existing `dashboard/__init__.py` is already tracked and valid; no new initializer or import workaround needed.
- `pyproject.toml` discovery now includes `app*` and `dashboard*`, including dashboard Python submodules.
- Added dashboard package data for `theme.css` and `vehicle_component/*.html`. Existing CSS/component paths
  are relative to module files and work in an installed package. Existing app/public_data JSON inclusion remains.
- Imports and application architecture are unchanged. No sys.path modification was introduced.
- Optional `benchmarks/results.json` remains repository-root-relative, with its existing empty state outside a
  checkout; it is not required to start the public dashboard. Community Cloud should launch from repository root.

### Exact files modified

- `pyproject.toml`: package discovery and dashboard asset inclusion.
- `PROJECT_PROGRESS.md`: this checkpoint and actual verification results.

### Verification

- Focused dashboard/public/vehicle/reviewer UI regressions: `-m pytest tests/unit/test_dashboard.py tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_reviewer_login.py -q --basetemp=artifacts/dashboard_package_regression -p no:cacheprovider --disable-warnings` - **88 passed in 22.80s**, 91 upstream mongomock deprecation warnings.
- Ruff: `-m ruff check dashboard tests/unit/test_dashboard.py tests/unit/test_public_samples.py tests/unit/test_vehicle.py tests/unit/test_reviewer_login.py` - **passed**.
- Scoped Mypy: `dashboard/streamlit_app.py dashboard/public_workspace.py dashboard/investigation_workspace.py dashboard/reviewer_login.py dashboard/vehicle.py dashboard/vehicle_workspace.py` - **passed, 6 source files**.
- Fresh installation: created a new venv without system site-packages under ignored `artifacts/dashboard-package-check-7af373dc/`. Copied current app/dashboard/pyproject sources to its isolated source directory so build products do not touch the working source tree. Ran `pip install .` with existing requirements-lock.txt as constraints, using normal isolated wheel building. Initial sandbox network restrictions blocked setuptools downloads; approved elevated installation was used for the verification environment only.
- Clean installation completed successfully using `pip install .` with the existing lock as constraints. The new venv does not use system site-packages; the existing development environment was not modified.
- From the separate empty run directory, executed the fresh venv interpreter with `-I installed_smoke.py`. The source checkout/staging source were absent from sys.path. All seven checked package/module imports resolved inside the new venv site-packages; the installed Streamlit entry point was found and executed successfully through AppTest twice (default public view and revision-drift sample selection). Both dashboard assets (CSS and vehicle HTML) and both packaged public snapshots were present and validated. HTTP requests were forbidden during public UI rendering. No sys.path workaround was used.
- Fresh environment `-m pip check` - **No broken requirements found**.
- Ignored verification evidence is under `artifacts/dashboard-package-check-7af373dc/`; the installed smoke script and log are retained there. No diagnostic helper was added to tracked application code.
- `git diff --check` - **passed**; only the two listed tracked files changed.

This is local Windows/Python 3.13.3 verification, not a Streamlit Community Cloud/Linux deployment result.
No deployment, commit or push was performed. Historical audit records and public snapshot contents were untouched.


## Phase 13B - Production OIDC Authentication (2026-11-13)

**Status: application implementation and local verification completed; real hosted authentication/deployment
acceptance remains blocked on tenant, secrets and operational setup.** Preserved all existing uncommitted
Phase 13A changes. No production configuration/secret was provisioned, no historical record was changed,
and no deployment, commit, push or live Groq call was performed.

### Verified prerequisites and architecture

- Before editing, inspected installed Streamlit **1.67.0**, its `user_info.py` token proxy, auth configuration
  handling and native Starlette OAuth routes. Confirmed named `st.login("auth0")`, top-level
  `expose_tokens=["access"]`, `st.user.tokens["access"]`, state/nonce and PKCE support. Inspected Authlib's
  authorize_params handling after installation. A test using the actual installed OAuth client confirms the
  generated authorization URL includes the dedicated audience, code flow, requested scope, state, nonce and
  S256 challenge. A named provider is used so audience is forwarded as an authorization parameter.
- Checked official Auth0 custom-API and Free-plan documentation. Use hosted login/custom API access tokens,
  not paid provider Role Management or token exchange. Engineering permissions come from controlled MongoDB
  issuer/subject grants; new authenticated accounts receive identity-only investigation_reader, never engineering
  permissions. Provider quotas/features require actual tenant verification before release.
- PyJWT/Authlib/cryptography were initially absent. Installed standard Authlib 1.9.5, PyJWT 2.15.1 and
  cryptography 50.0.2 (plus cffi 2.1.1, joserfc 1.8.0, pycparser 3.12) in the project venv. Initial sandbox
  download was denied; approved elevated installation succeeded. Existing lock entries were retained and only
  these additions appended. No custom cryptographic primitives or unrelated dependency upgrades were introduced.

### Implemented authentication and authorization

- Independent FastAPI RS256 validation: fixed algorithm, trusted HTTPS issuer-derived discovery/JWKS,
  issuer/audience, required sub/iat/exp/azp/scope, allowed client, autoplm:access scope, one-hour maximum
  lifetime and five-second clock leeway. Reject malformed/invalid-signature, wrong issuer/audience, expired,
  ID-token-shaped and machine-credential tokens. Token-supplied key URLs are never fetched.
- JWKS responses are capped at 64 KiB/16 signing keys and verified RSA key sizes; cache TTL is 300 seconds,
  refresh attempts are limited to once per 30 seconds with bounded network time/no redirects. Rotation and
  unavailable/malformed provider results fail closed. Valid cached keys are not replaced by malformed data.
- Runtime grants use trusted issuer + verified subject, primary reads and majority writes. Grants are read
  on each authenticated request, so enabled-state revocation denies subsequent engineering requests without
  waiting for token expiry. Email/profile/role claims and caller actor fields cannot grant access or identity.
  Existing ReviewPrincipal and decision response schemas remain intact; audit subject comes from verified sub.
- Added a trusted-host provisioning CLI using a separate protected provisioning URI. There is no public or
  reviewer API for granting roles. Grant enabled state plus appended history update atomically, with existing
  Repository.audit mirroring. Mirror failures can occur after the authoritative grant/history commits; operators
  must inspect state before retrying. Historical investigation/promotion audit records were not modified.
- Optional hosted login forwards only access tokens over the configured HTTPS backend path. Production has
  no manual static-token entry/fallback. Logout/account switches and backend identity failures/expiry clear
  private state/navigation. The native identity cookie does not extend access-token lifetime. No automatic
  refresh-token lifecycle is implemented; reauthentication is required after expiry. Logout does not globally
  invalidate tokens held in another session; role revocation blocks subsequent protected requests.
- Local static credentials remain separate in local mode. Production/staging startup now performs concrete
  OIDC discovery/JWKS, authenticated verified-TLS MongoDB and initialized shared-security-policy/index checks;
  unknown environments/incomplete configuration remain blocked. No bypass/approval flag was added. These
  checks are not a substitute for real provider callback/permission and production deployment acceptance.

### Shared abuse controls

- Atomic durable MongoDB fixed UTC-window budgets keyed by verified issuer/subject: 60 authenticated
  requests/minute, six executions/minute, ten decisions/minute; LLM one/minute and ten/day when explicitly
  enabled. Live LLM execution defaults off. Token rotation does not reset quotas; TTL indexes clean old windows.
- Two durable global execution slots plus per-resource decision serialization coordinate processes. Locks have
  no automatic expiry to avoid overlapping old/new work. A crashed worker can block capacity: approved operators
  must verify affected workers stopped and perform owner-conditional recovery, recording history/audit.
- Production body cap 2,000,000 bytes and ten-second receive deadline; bounds of 12 investigation steps,
  100 simulation ticks, ten generated fleets and 500 uploaded records. Local workflows retain their previous
  bounds. Existing provider/tool bounds, terminal review CAS and promotion integrity/rollback gates are retained.
- 429 responses include Retry-After. Security logs contain fixed categories only, without tokens, claims,
  Authorization headers or database/provider exception text. Full centralized alerting/denial retention and
  anonymous edge flood controls are not implemented. There is no general forced interruption of synchronous
  engineering execution; production load/time/resource acceptance remains necessary.

### Exact Phase 13B files (in addition to preserved Phase 13A changes)

Created:

- `app/oidc_auth.py`
- `app/security_store.py`
- `app/execution_security.py`
- `dashboard/reviewer_login.py`
- `scripts/manage_reviewers.py`
- `tests/unit/test_oidc_auth.py`
- `tests/unit/test_reviewer_login.py`
- `.streamlit/secrets.example.toml` (empty secret fields/placeholders only)
- `requirements.txt`

Modified:

- `app/api.py` (verified startup interlock and execution/decision security dependencies)
- `app/review_auth.py` (production JWT/grant boundary; separate local registry preserved)
- `app/repository.py` (bounded connection pools and majority write acknowledgment)
- `dashboard/streamlit_app.py`
- `dashboard/investigation_workspace.py`
- `pyproject.toml` (Streamlit auth extra/minimum 1.67 and PyJWT crypto dependency)
- `requirements-lock.txt` (six auth/runtime dependencies appended)
- `.env.example`
- `tests/integration/test_mongodb.py`
- `README.md`
- `PROJECT_PROGRESS.md`
- `docs/PRODUCTION_READINESS.md`

### Actual verification

Commands use `.\.venv\Scripts\python.exe` with Python **3.13.3**. Authentication tests use ephemeral
locally generated RSA signing keys and mocked identity metadata/network; no real Auth0 authentication was run.

- Selected combined regressions: `-m pytest tests/unit/test_oidc_auth.py tests/unit/test_reviewer_login.py tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_investigation_workspace.py tests/unit/test_security_boundaries.py tests/unit/test_investigation_api.py tests/unit/test_investigation_review.py tests/unit/test_review_identity.py tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/unit/test_mapping_workflow.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_vehicle.py tests/unit/test_dependencies.py tests/unit/test_mechanical.py tests/unit/test_what_if.py tests/unit/test_investigation.py tests/unit/test_investigation_llm.py tests/unit/test_investigation_reliability.py -q --basetemp=artifacts/phase13b_regression -p no:cacheprovider --disable-warnings` - **546 passed in 41.34s**, including **40 new OIDC/security/UI cases** and all 64 Phase 13A public tests. This is selected coverage, not the entire unit suite. 678 warnings originate from mongomock's deprecated datetime.utcnow in TTL handling; warning display was abbreviated, not converted into successes or ignored failures.
- Real MongoDB: `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017`, `-m pytest tests/integration/test_mongodb.py -q --basetemp=artifacts/phase13b_mongodb -p no:cacheprovider` - **12 passed in 13.27s**. Added real shared reviewer grant/revocation/audit, quotas, concurrency locks and majority-write checks. Only isolated random autoplm_test_* databases were created/dropped.
- Ruff: all **23 currently changed Python files** (Phase 13A plus 13B) - **passed**.
- Scoped Mypy: `app/api.py app/review_auth.py app/repository.py app/oidc_auth.py app/security_store.py app/execution_security.py dashboard/streamlit_app.py dashboard/investigation_workspace.py dashboard/reviewer_login.py scripts/manage_reviewers.py` - **passed, 10 source files**.
- `-m pip check` - **No broken requirements found**.
- Secrets example TOML parsing - passed; no values printed.
- Direct comparison against the two recorded Phase 13A canonical artifact hashes - **2/2 unchanged**, with each packaged artifact revalidated.
- `git diff --check` - passed on the final patch.
- During iteration, mongomock could not implement Database.with_options(write_concern=majority); the test adapter asserts primary/majority options and returns the mock database. Production enforcement was retained and separately exercised against real MongoDB. Initial Mypy annotations were corrected. No engineering authorization/validation gate was relaxed to fix tests.

### Remaining deployment blockers / next step

- Configure a real Auth0 Regular Web Application/custom API: RS256, 3600-second access-token lifetime,
  autoplm:access scope, matching client ID, Basic token-endpoint authentication, exact HTTPS callback/origin/
  logout URLs. Verify an actual hosted code exchange and API access token on the selected Free tenant.
- Supply protected Streamlit cookie/client secrets, matching issuer/audience/client values, explicit non-local
  environment and HTTPS backend URL. No real tenant/client secrets or production credentials were configured.
- Provision Atlas runtime/operator identities with verified TLS, primary security reads, grant read-only runtime
  access, scoped quota/lock/engineering writes, append-only audit rights, index permissions and network
  allowlists. Initialize shared security state and provision only approved reviewer subjects. Real Atlas M0,
  backup restoration and least-privilege acceptance remain unverified.
- Verify patched Python 3.13/Linux installs, Community Cloud/Render cold-start behavior and resource ceilings,
  actual browser login/logout/account switching/expired tokens, operational lock recovery and capacity/load.
  No claim of production readiness, live hosted login, installed-wheel or cloud/browser acceptance is made.
- Complete operational security logging/alerting, edge abuse handling, dependency vulnerability review and
  resource/tenant policy before real private engineering use. No distributed work queue or hard synchronous
  cancellation was added. Already-running authorized work is not retroactively stopped by revocation.
- Follow the exact configuration/provisioning/deployment roadmap in docs/PRODUCTION_READINESS.md; obtain
  explicit deployment approval only after prerequisites and measured acceptance pass. Do not set local mode
  or disable lifespan/security checks to bypass verification. Historical forged approval remains preserved
  and excluded from public samples/authorized production baseline import.


## Phase 13A - Public Demonstration Architecture (2026-11-13)

**Status: implemented; production authentication/deployment remain blocked pending Phase 13B.** Initial
working tree was clean. Existing Phase 12 protections and all historical records were preserved. No OIDC
provider code, deployment, live LLM call, commit or push was introduced.

### Implemented capabilities and decisions

- Added a strict nested Pydantic public projection contract and versioned catalog. Two curated snapshots
  (`synthetic-equivalent`, `synthetic-hardware-revision-drift`, each version 1.0.0) contain recorded engineering
  check summaries, selected-variant twin fingerprints/differences, offline investigation reports, allowlisted
  evidence/record facts, findings, missing evidence, uncertainties and recommendations.
- Generator inputs are fresh `app.data.generate(1, seed=42, source="A")` data only (13 canonical records),
  with an explicit brake hardware revision Z modification for the drift scenario. Existing deterministic
  verification/twin/investigation functions compute results. The migration summaries describe those checks
  and selected-variant comparison, not a newly persisted migration job or publication. No fabricated approval
  or benchmark is represented. Offline investigations can remain partial and disclose missing evidence.
- Catalog schema 1.0, projection public-allowlist-v1, source/target input hashes, original report hash and
  canonical public-payload SHA-256 preserve reproducibility/provenance. Evidence source_pointer refers to
  the original offline report, not a public raw-report/file endpoint. Hashes detect drift, not malicious
  replacement of an entire trusted release; artifact review remains necessary.
- `GET /public/samples` and `GET /public/samples/{sample_id}` read package resources only. Unknown sample
  or historical job IDs return 404. No arbitrary identifier/path becomes a database or filesystem lookup.
  Extra projection fields and artifact/hash mismatches are rejected; detail corruption returns sanitized 503.
- No raw MongoDB records, audit exports, credentials, registry contents or internal provider payloads are
  exposed. Only explicit synthetic record facts are retained. The historical forged job/identity/audit event
  is absent from the catalog and never used to generate samples. No application database history was changed.
- All private job/report/approved-record reads and dataset/migration/simulation/investigation execution now
  require `authorized_reviewer`. Persisted investigation report creation, queue, retrieval and history also
  require this role; reader-only accounts retain identity discovery but receive 403 on engineering routes.
  Existing promotion, repair/mapping and ACCEPT/REJECT service safeguards remain unchanged.
- Streamlit defaults to a public snapshot browser without backend calls or login. Reviewer-only navigation
  appears after backend-authenticated reviewer authorization. The backend URL is operator-configured rather
  than visitor-editable. Local bearer entry is labelled development-only and hidden outside local mode.
  Credentials are forwarded on private calls/exports; redirects are not followed on the generic request path.
  Removing/changing reviewer identity clears private session state and restores safe navigation.
- Investigation Workspace checks the reviewer role independently, including standalone rendering. Existing
  UI/HTTP fixtures were adapted to authenticate valid workflows and reject reader access. The shared local
  test credential fixture was moved to tests/conftest.py and reused rather than bypassing authorization.
- Production startup interlock and local credential restriction are unchanged. Public Streamlit browsing can
  use packaged assets without launching the API; this does not authorize a non-local API launch.

### Exact files created or modified

Created:

- `app/public_samples.py`
- `app/public_data/catalog.json`
- `app/public_data/synthetic-equivalent.json`
- `app/public_data/synthetic-hardware-revision-drift.json`
- `dashboard/public_workspace.py`
- `scripts/build_public_samples.py`
- `tests/unit/test_public_samples.py`

Modified:

- `app/api.py`
- `dashboard/streamlit_app.py`
- `dashboard/investigation_workspace.py`
- `pyproject.toml` (include JSON snapshots as app package data; no dependency changes)
- `tests/conftest.py`
- `tests/integration/test_mongodb.py`
- `tests/unit/test_dashboard.py`
- `tests/unit/test_investigation_api.py`
- `tests/unit/test_investigation_review.py`
- `tests/unit/test_investigation_workspace.py`
- `tests/unit/test_security_boundaries.py`
- `README.md`
- `PROJECT_PROGRESS.md`
- `docs/PRODUCTION_READINESS.md`

### Verification

Commands use `.\.venv\Scripts\python.exe`; no live provider calls were made.

- Focused: `-m pytest tests/unit/test_public_samples.py -q --basetemp=artifacts/phase13a_public_tests -p no:cacheprovider` - **64 passed in 16.76s**. Coverage includes every private route with missing/invalid/reader credentials before database resolution, public method restrictions, no-MongoDB/no-registry operation, path/unknown IDs, nested field allowlists, incident exclusion, hashes, deterministic regeneration, corruption failure and public Streamlit browsing with no HTTP requests.
- Combined selected regressions: `-m pytest tests/unit/test_public_samples.py tests/unit/test_dashboard.py tests/unit/test_investigation_workspace.py tests/unit/test_security_boundaries.py tests/unit/test_investigation_api.py tests/unit/test_investigation_review.py tests/unit/test_review_identity.py tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/unit/test_mapping_workflow.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_vehicle.py tests/unit/test_dependencies.py tests/unit/test_mechanical.py tests/unit/test_what_if.py tests/unit/test_investigation.py tests/unit/test_investigation_llm.py tests/unit/test_investigation_reliability.py -q --basetemp=artifacts/phase13a_regression_final -p no:cacheprovider` - **506 passed in 39.16s** (selected regressions, not the complete unit suite).
- Real MongoDB: `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017`, `-m pytest tests/integration/test_mongodb.py -q --basetemp=artifacts/phase13a_mongodb -p no:cacheprovider` - **11 passed in 13.84s**. Only random `autoplm_test_*` databases were created/dropped; no application history was edited.
- Ruff on all 14 changed Python modules/tests - **passed**.
- Scoped Mypy: `app/api.py app/public_samples.py dashboard/streamlit_app.py dashboard/public_workspace.py dashboard/investigation_workspace.py scripts/build_public_samples.py` - **passed, 6 source files**.
- Initial focused run had two test setup errors from a missing temporary-directory parent and two relative AppTest path failures. Corrected test paths/temp location; focused run above passed. The initial combined run had 505 passes and one obsolete reader-access expectation; updated that expectation to the approved reviewer-only policy before final verification. No engineering gate was weakened.

### Limitations and Phase 13B

- No production OIDC, token expiry/JWKS handling, verified issuer/subject role provisioning or SSO session
  lifecycle exists yet. Do not deploy the API in local mode or remove the startup block to fit free hosting.
- Public samples are two frozen offline projections, not live jobs, complete raw investigation reports,
  executed publication or proof of physical fit/safety. Public selection cannot generate/repair/simulate/decide.
  Raw original reports are intentionally not published; their hashes/pointers support offline reproduction.
- Production quotas/rate limits/concurrency budgets, resource/tenant authorization, full execution actor
  attribution, durable denial logs and complete logging/redaction controls remain work.
- Community Cloud, Render Free and Atlas M0 configuration, clean Linux install/wheel/browser acceptance,
  startup/cold-start behavior, TLS/database permissions/backups and production reviewer acceptance remain
  unverified. Existing services were not restarted and no live browser/cloud verification is claimed.
- Next step: implement Phase 13B verified OIDC access-token validation and controlled reviewer grants with
  independent server-side enforcement, then abuse controls and free-hosting verification. Update both public
  documentation and this tracker with actual results; deployment still requires explicit approval.


## Phase 12 - Production Readiness & Security Hardening (2026-11-13)

**Status: focused security hardening implemented; production readiness remains blocked.** Started from clean
`main` at `95db5b3`, matching `origin/main` (zero commits ahead/behind). No pre-existing uncommitted files
were present or overwritten. No deployment, live Groq call, commit or push was performed.

### Audit, changes and engineering decisions

- Inspected every API route and existing principal/review/service/repository boundaries. The full endpoint
  matrix is in [docs/PRODUCTION_READINESS.md](docs/PRODUCTION_READINESS.md).
- Fixed unauthenticated repair proposals, repair decisions and mapping decisions. All now require the existing
  `authorized_reviewer` dependency. Server-derived principal subject is passed into existing service methods;
  legacy actor fields remain optional/deprecated for client compatibility and cannot override audit identity.
  The repair proposal no longer uses the provider mode as proposed_by.
- Promotion and persisted investigation report/review gates were already authenticated. Preserved their role
  semantics, strict validation, terminal decision history, source/staging digests, lock/publication/rollback
  behavior and engineering safeguards. No service, repository, fingerprint or engineering-rule code changed.
- Updated the existing Agent Review Queue to use a password-type credential, backend `/review/me` identity
  and bearer forwarding for mapping, repair and promotion. Caller-entered reviewer name removed. Reader
  promotion remains denied by the backend; the UI displays an error instead of losing it during a rerun.
- Added no-store/nosniff response headers, generic 404/409 domain errors and sanitized legacy dashboard
  request errors. Status codes and validation reports remain available; this is not a complete logging audit.
- Added an explicit local-only environment boundary: default `AUTOPLM_ENVIRONMENT=local` preserves local
  workflows; any other value blocks API startup and static-credential authentication. This deliberately blocks
  production launch until a genuine provider integration is implemented and verified. No replacement auth
  mechanism or production-ready authentication claim was introduced.
- Reviewed environment settings, local MongoDB Compose, CORS absence, private service topology, TLS/proxy,
  readiness and error handling. Added ignored local environment/temp patterns; no credential values added.

### Historical incident disposition

Original job `1159cf031e93874f8a12c0a1`, approved_by `forged-user`, 26 records and audit event
`6bf86c49-04f7-4691-95a8-7d98841aa03e` remain historical evidence. Prior runtime findings below are
preserved, including the uncertainty about reload failure. No application database record or historical
identity was edited. Disposition is synthetic incident/local acceptance evidence only, excluded from production
baseline import/use pending an independently authorized baseline. This is a documented operational restriction,
not an implemented quarantine flag. Phase 12 tests use mock or isolated random integration databases.

### Exact files changed

- `app/api.py`: reviewer dependencies/actor enforcement, startup interlock, safe errors and response headers.
- `app/review_auth.py`: reject local static credentials outside local mode; hashing/comparison unchanged.
- `dashboard/streamlit_app.py`: authenticated decision controls/requests and sanitized error handling.
- `tests/unit/test_security_boundaries.py` (new): 23 focused security/dashboard regression cases.
- `.env.example`: documented local-only environment setting; no populated registry or secret.
- `.gitignore`: ignore local `.env.*` files (retain example) and Phase 12 temporary test directories.
- `docs/PRODUCTION_READINESS.md` (new): route audit, incident disposition, deployment architecture,
  provider choices, MongoDB controls, production blockers and ordered deployment/restart instructions.
- `README.md`: Phase 12 capability/limitations, corrected legacy actor/RBAC descriptions and guide link.
- `PROJECT_PROGRESS.md`: this implementation/verification checkpoint; previous history retained.

### Tests and verification

Commands use `.\.venv\Scripts\python.exe`; no live provider was invoked.
New coverage: missing/invalid/reader credentials on all three newly protected routes, forged actor ignored,
server identity persisted on repair propose/reject, production/staging startup refusal, static credentials
rejected outside local mode, sanitized exceptions/headers, and reviewer/reader dashboard promotion behavior.
The first broader run exposed an error-display problem on reader denial; fixed before the final run.

- Focused security tests: `-m pytest tests/unit/test_security_boundaries.py -q --basetemp=.pytest_phase12/focused_final -p no:cacheprovider` - **23 passed in 9.71s**.
- Final combined regression: `-m pytest tests/unit/test_security_boundaries.py tests/unit/test_promotion_authorization.py tests/unit/test_review_identity.py tests/unit/test_investigation_review.py tests/unit/test_persistence_api.py tests/unit/test_dashboard.py tests/unit/test_mapping_workflow.py tests/unit/test_investigation_api.py tests/unit/test_investigation_workspace.py tests/unit/test_migration.py -q --basetemp=.pytest_phase12/regression_final -p no:cacheprovider` - **207 passed in 48.57s** (selected tests, not the complete unit suite).
- Real MongoDB: `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017`, `-m pytest tests/integration/test_mongodb.py -q --basetemp=.pytest_phase12/integration -p no:cacheprovider` - **11 passed in 17.19s**. Tests create/drop only random `autoplm_test_*` databases; existing application evidence untouched.
- Ruff: `-m ruff check app/api.py app/review_auth.py dashboard/streamlit_app.py tests/unit/test_security_boundaries.py` - **passed**.
- Scoped Mypy: `-m mypy app/api.py app/review_auth.py dashboard/streamlit_app.py` - **passed, 3 source files**.
- `git diff --check` - passed on the final patch.

### Remaining blockers and next step

Production identity/SSO and token lifecycle are unimplemented. Public prototype job/data/report/execution
routes still need authenticated, resource-scoped access and request budgets before external exposure.
Local Compose has no database authentication and is not production configuration. Production MongoDB
TLS/least privilege/index provisioning, independent audit retention, backup/restore, TLS/session/proxy,
logging/redaction/rate controls, dependency vulnerability review and supervised startup remain unverified.
Local services on 8010/8510 were not restarted or browser-tested with these edits; new UI verification uses
AppTest with FastAPI and a mocked repository. The prior live local acceptance results remain historical,
not a fresh Phase 12 live-browser claim. No deployment artifacts were applied or historical data rewritten.

Next recommended grouped change: choose the organization identity provider and implement/verify its
resource-server/session integration, then close the remaining public-route policy gaps before permitting a
non-local launch. Follow the production guide's ordered verification checklist; request deployment approval
only once those blockers are resolved. Do not change local mode to bypass the interlock.


## Local acceptance and promotion security verification (2026-11-13)

**Status: Selected security tests and the live local offline investigation/review workflow passed. Deployment was not performed.** Preserved all pre-existing uncommitted work. No application authorization, engineering, API or persistence logic was changed in this task; the protected endpoint source was already correct.

### Incident cause and runtime correction

- Confirmed job `1159cf031e93874f8a12c0a1` was approved with `approved_by=forged-user`, 26 materialized records, and original `promotion_authorized` audit event `6bf86c49-04f7-4691-95a8-7d98841aa03e` at `2026-11-12T20:17:38.716000+00:00`. Read but did not delete, rewrite or repair that event/identity.
- The serving `/openapi.json` on 8000 identified AutoPLM but advertised no promotion security requirement, contrary to the source dependency. Two native Uvicorn supervisor/worker trees were present, alongside Docker/WSL listeners on the default development ports. This was stale unprotected runtime code being reached, not a demonstrated bypass of the current `authorized_reviewer` dependency. Why the old reload supervisors failed to refresh is not independently established.
- Stopped the native AutoPLM API trees and started one isolated loopback API at `http://127.0.0.1:8010`, without reload. The actual served application object was inspected before serving: module path `C:\Users\KIIT\Desktop\AutoPLM Twin\app\api.py`, promotion parameters include `principal`, and dependencies include `authorized_reviewer` and `get_service`. Live OpenAPI exposes HTTPBearer for promotion. Port 8000 then identified the unrelated Equipment Reliability Prediction API; its containers were preserved.
- Preserved the matching original backend environment and original owner-protected token; did not regenerate/expose it or print a registry. A temporary memory-only reader credential was provisioned for acceptance and revoked afterward. Local Streamlit is available on `http://127.0.0.1:8510`, explicitly targeting 8010. No deployment or public binding was introduced.
- Actual live authorization results: correct reviewer identity 200; incorrect credential 401; unauthenticated `{"approve":true,"actor":"forged-user"}` against the existing job 401; reader promotion 403. No authenticated promotion was reissued against the existing job. New-promotion actor/audit identity was proved in isolated regression databases instead.

### Existing baseline and actual Streamlit workflow

- Existing publication/source integrity, schema/reference checks and selected twin fingerprint passed using the Phase 4B loader. All 26 records remain unchanged; selected F0000-standard fingerprint is `7fe9acfe2ef1e46c4bca359dbc6077adfab01822a1f28b7561badd9da1ed568d`. Usable for local synthetic acceptance, with the original unauthorized approval clearly retained as an incident; it is not retroactively a legitimate engineering approval.
- Streamlit AppTest exercised the real entry point against live local FastAPI/MongoDB, not mocked HTTP: authenticated identity, selected the existing approved baseline/variant/component, submitted real offline investigation reports, inspected retrieved evidence/provenance and missing conditions, and submitted explicit confirmed recommendation decisions.
- ACCEPT report: `7a42d001-8637-49a8-90fd-cd19c6fb32a8` — persisted accepted, six evidence entries, three missing conditions, one decision with the authenticated reviewer and successful audit mirror.
- REJECT report: `03ae4e52-0be0-4d20-a43b-819eb2b64cbb` — persisted rejected, six evidence entries, three missing conditions, one decision with the authenticated reviewer and successful audit mirror.
- Reader decision submissions returned 403 on both reports; terminal decision controls were disabled after refresh. Temporary reader removal was verified by 401 afterward. Original job document, all approved records and every original audit document were compared unchanged. Only the two authorized acceptance reports, their decisions and appended audit mirrors were added to application data; no new application dataset or repeated promotion was performed.
- Secret-free evidence is retained in ignored `artifacts/local-acceptance-evidence.json`, with a small runtime outcome log. Removed obsolete `.pytest_tmp/reviewer_auth_runtime.py` and `artifacts/local_acceptance_controller.py` after completion; active local services continue running with the inspected application in memory. Useful source test fixtures and persisted evidence were preserved.

### Tests and static checks

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Selected regression suite | `-m pytest tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/unit/test_migration.py tests/unit/test_additional_gates.py tests/unit/test_review_identity.py tests/unit/test_investigation_review.py tests/unit/test_investigation_workspace.py tests/unit/test_dashboard.py tests/unit/test_vehicle.py tests/unit/test_investigation_api.py -q --basetemp=.pytest_tmp/local-security-acceptance -p no:cacheprovider --tb=short` | **163 passed in 54.68 seconds** |
| Real MongoDB integration | `-m pytest tests/integration/test_mongodb.py -q --basetemp=.pytest_tmp/local-security-mongodb -p no:cacheprovider --tb=short`, explicit `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` | **11 passed in 20.32 seconds** |
| Strengthened real actor/audit assertions | `-m pytest tests/integration/test_mongodb.py -k real_api_promotion_and_reports -q --basetemp=.pytest_tmp/local-authenticated-audit -p no:cacheprovider --tb=short` | **1 passed, 10 deselected in 2.32 seconds** |
| Ruff | `-m ruff check app/api.py app/review_auth.py dashboard/investigation_workspace.py dashboard/streamlit_app.py tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/unit/test_review_identity.py tests/unit/test_investigation_review.py tests/unit/test_investigation_workspace.py tests/unit/test_dashboard.py tests/integration/test_mongodb.py` | **Passed**, including the strengthened test recheck |
| Scoped Mypy | `-m mypy app/api.py app/review_auth.py dashboard/investigation_workspace.py dashboard/streamlit_app.py` | **Success, four source files** |

- Added exact unauthenticated forged-user wire-request regression, asserting 401, unchanged job, no publication and no authorization audit event. Strengthened existing real MongoDB API promotion regression: forged body actor is ignored, and both `approved_by` and audit actor equal the authenticated test subject. Real integration fixture datasets exist only in random isolated `autoplm_test_*` databases and are cleaned by existing fixtures, separate from application data.
- No full unit suite, browser pixel/keyboard acceptance, live Groq/model request, deployment, commit or push. Live workflow was executed through Streamlit widgets/AppTest; no claim of manually observed browser behavior is made.

### Exact changed files and deployment prerequisites

- Modified in this task: `tests/unit/test_promotion_authorization.py`, `tests/integration/test_mongodb.py`, `README.md`, `PROJECT_PROGRESS.md`. No production code changed. Pre-existing uncommitted API/UI/identity work remains intact.
- Retained ignored evidence JSON/logs; removed only the two obsolete helper scripts created for diagnosis/acceptance. No historical audit deletion or identity rewrite occurred. No token/credential hash/complete registry was exposed.
- Use the isolated 8010/8510 origins; old 8000/8501 ports also belong to another local project and must not be treated as authoritative AutoPLM endpoints. Restart from a single supervised launch path with explicit environment and verify negative authorization after restart; do not rely solely on source/reload state.
- Deployment prerequisites: production identity and secret lifecycle, authorization for remaining legacy mutation routes, documented disposition/quarantine of historically unauthenticated baselines, TLS/session controls, single non-reloading process supervision/configuration validation, and MongoDB least privilege/backups/network/readiness policy. The static local credential registry, temporary token storage and local acceptance servers are not production deployment infrastructure.

## Focused promotion authorization hardening (2026-11-13)

**Status: Implemented and verified.** Preserved all pre-existing uncommitted identity/workspace/documentation changes. No new phase or deployment work was started.

- Before: `POST /jobs/{job_id}/promote` accepted unauthenticated requests and passed caller-supplied `Decision.actor` to the promotion service. After: it requires existing `authorized_reviewer`, and passes only `ReviewPrincipal.subject` as the audit/approval actor. Missing/invalid credentials are 401, reader-only credentials 403 and disabled registry 503.
- `Decision` is shared with repair approval, so it remains unchanged. Added promotion-specific `PromotionDecision`: strict `approve`, optional deprecated validated `actor` ignored for compatibility. New callers can omit actor; forged actor strings cannot change audit identity or `approved_by`.
- `app/service.py` was not modified. Existing explicit approval, verified status, staging digest, fresh verification, concurrency lock/revision checks, publication manifests, audit and rollback/idempotence behavior are preserved. ACCEPT of an investigation recommendation remains separate from explicit promotion.
- Added 13 focused cases for unauthenticated/invalid/reader denial, service non-invocation on denial, authenticated promotion with and without forged actor, authoritative audit/approved-by identity, idempotence, unverified states, tampered staging despite matching cached digest, explicit false approval, missing job and disabled registry. Existing API tests now provision real test bearer credentials so they still exercise body validation/publication gates rather than stopping at 401.

### Actual verification

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Focused and relevant unit/API regressions | `-m pytest tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/unit/test_migration.py tests/unit/test_additional_gates.py tests/unit/test_review_identity.py tests/unit/test_investigation_review.py -q --basetemp=.pytest_tmp/promotion-authorization -p no:cacheprovider --tb=short` | **107 passed in 14.58 seconds** |
| Relevant real MongoDB API case | `-m pytest tests/integration/test_mongodb.py -k real_api_promotion_and_reports -q --basetemp=.pytest_tmp/promotion-auth-mongodb -p no:cacheprovider --tb=short` with explicit `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` | **1 passed, 10 deselected in 3.22 seconds** |
| Ruff | `-m ruff check app/api.py tests/unit/test_promotion_authorization.py tests/unit/test_persistence_api.py tests/unit/test_api_benchmark.py tests/integration/test_mongodb.py` | **Passed** |
| Scoped Mypy | `-m mypy app/api.py app/review_auth.py` | **Success, two source files** |

Real MongoDB verification used the existing isolated random test database fixture, not application data. No full unit suite, live Groq, browser, deployment or benchmark experiment was run; existing benchmark calculations ran only as their unit regression test.

### Exact files changed and remaining limitations

- Created: `tests/unit/test_promotion_authorization.py`.
- Modified: `app/api.py`, `tests/unit/test_persistence_api.py`, `tests/unit/test_api_benchmark.py`, `tests/integration/test_mongodb.py`, `README.md`, `PROJECT_PROGRESS.md`.
- Authentication implementation, role definitions, promotion service and unrelated backend/UI logic were unchanged. No credentials were exposed or hardcoded into application code. No dependencies, commit or push.
- API promotion now requires an authorized bearer credential. The existing legacy dashboard promotion button still sends only actor/approval; it will correctly receive 401 until separately integrated with authenticated identity. That UI change was not included in this endpoint-focused task.
- Authentication remains a local static registry with no SSO/MFA/expiry/per-job scope. Other legacy mapping/repair approval APIs and trusted in-process service/CLI callers remain outside this specific HTTP-boundary hardening. No production-ready or system-wide authorization claim is made.

## Phase 4E — Investigation Workspace Integration (2026-11-12)

**Status: Implemented and verified with mocked-HTTP Streamlit tests and relevant UI/API regressions. Live browser/deployment acceptance remains unverified.** Reused the already implemented `/review/me`; it was not modified in this task. Initial working tree contained the preceding identity-endpoint changes, which were preserved.

### Architecture discovered and implementation

- Confirmed active entry point `dashboard/streamlit_app.py`; `dashboard/app.py` no longer exists. Existing Streamlit light theme, sidebar navigation, HTTP backend and vehicle workspace were retained. No additional API gap was found after identity discovery became available.
- Added `dashboard/investigation_workspace.py` and one navigation item. New workspace has an Investigation console and Saved reports/human review tab. All durable operations use existing FastAPI routes, with existing Pydantic response models; no backend engine, repository, auth mechanism or persistence was recreated in Streamlit.
- Password-masked bearer input is session-scoped. Requests attach Authorization headers, do not follow redirects, and never render exception/header/provider body text. Identity and roles come only from `/review/me`; no arbitrary reviewer field or registry access exists. Identity is fetched each rerun and report IDs are scoped to backend/subject. UI role hints do not replace backend decision authorization.
- Approved baseline selection uses `/jobs` filtered to approved status and `/jobs/{id}/approved`. Available variants/components come from the actual publication. Natural-language request, selected context and existing offline/LLM mode are submitted to `/jobs/{id}/investigation-reports`; provider credentials/settings remain backend-only. No live model availability is assumed. Submission has a loading spinner and explicit success/error states.
- Persisted reports are retrieved by ID or queue selection. Queue uses existing status/limit/offset contract; pending is the default. Every display/decision cycle reads persisted report/history rather than locally assigning review outcomes.
- Explorer renders request/intent, statuses, identified components/variants, tools/history, evidence IDs/classifications/record data, dependency paths/affected entities, deterministic findings, baseline fingerprint/digests/source provenance, missing evidence/uncertainties, recommendations and validated reasoning citations. Findings, potential exposure and LLM synthesis have distinct labels and safety explanations.
- ACCEPT/REJECT requires nonblank comments and explicit checkbox confirmation before any decision POST. Decision bodies contain only `decision` and `comments`. Backend denial/conflict/error remains authoritative. Successful submission reruns and reads actual report/queue/history; terminal reports disable submission and audit-mirror incompleteness is shown.
- All review actions retain recommendation-only semantics. No control for automatic migration approval, engineering modification, proposal application, publication, release or deployment was added. Existing legacy migration review UI remains unchanged and separate.

### Actual verification

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Relevant UI/API regression | `-m pytest tests/unit/test_investigation_workspace.py tests/unit/test_dashboard.py tests/unit/test_vehicle.py tests/unit/test_review_identity.py tests/unit/test_investigation_review.py tests/unit/test_investigation_api.py -q --basetemp=.pytest_tmp/investigation-ui-regression -p no:cacheprovider --tb=short` | **86 passed in 44.94 seconds** |
| Added reasoning-rendering/transport-redaction checks | `-m pytest tests/unit/test_investigation_workspace.py -k 'validated_reasoning or transport_failure' -q --basetemp=.pytest_tmp/investigation-ui-safety -p no:cacheprovider --tb=short` | **2 passed, 11 deselected in 7.10 seconds** |
| Ruff | `-m ruff check dashboard/investigation_workspace.py dashboard/streamlit_app.py tests/unit/test_investigation_workspace.py tests/unit/test_dashboard.py` | **Passed**, including after supplemental tests |
| Scoped Mypy | `-m mypy dashboard/investigation_workspace.py dashboard/streamlit_app.py` | **Success, two source modules** |

- Added 13 UI cases overall: approved-baseline filtering, authenticated subject/role, password masking, submission/persistent retrieval, actual evidence/missing conditions, manual report lookup, ACCEPT/REJECT/history/status refresh, confirmation/comments gate, reader-disabled decisions and backend 403, invalid credential handling, sanitized backend failure, empty queue/baselines, actual validated citation rendering, and transport exception credential redaction. ACCEPT/REJECT are parameterized cases. No combined 13-case timing is claimed beyond the recorded runs.
- HTTP transport is mocked to FastAPI TestClient backed by existing mongomock/service fixtures. Report setup and requests use actual existing offline models/engine; the validated-reasoning test uses a mocked summarizer with real citation validation. Tests do not contact external services or live providers. Existing ten-workspace navigation and nine vehicle tests passed, along with 56 identity/review/investigation API cases.
- Initial focused run had 10 passes and one test assertion mismatch: password type is a protobuf enum, not the string `password`. Corrected the assertion to use `PASSWORD`; the actual password input was already configured correctly. Corrected initial line lengths and request-mode typing; no feature/test was removed or disabled.
- No full unit suite, real MongoDB, live LLM/Groq evaluation, live browser, OTA Verifier test or benchmark was run. Prior real MongoDB results remain historical. Backend behavior was not modified.

### Exact files changed in Phase 4E

- Created: `dashboard/investigation_workspace.py`, `tests/unit/test_investigation_workspace.py`.
- Modified: `dashboard/streamlit_app.py`, `tests/unit/test_dashboard.py`, `README.md`, `PROJECT_PROGRESS.md`.
- The prior uncommitted identity prerequisite (`app/api.py`, `tests/unit/test_review_identity.py`, earlier documentation additions) remains present and unchanged by this task. `ARCHITECTURE.md` was not modified: this integrates the existing Streamlit→FastAPI→investigation/review design without changing its runtime architecture.
- No dependency, backend API, persistence/auth, engineering logic, fingerprint, migration safeguard, OTA Verifier or CI changes. No commit or push performed.

### Manual acceptance and remaining limitations

1. Start existing MongoDB/FastAPI and `python -m streamlit run dashboard/streamlit_app.py --server.address 127.0.0.1`. Configure the existing server review registry securely; use an already provisioned reviewer credential.
2. Prepare an approved synthetic job through the existing workflow. Open Investigation Workspace, authenticate, confirm backend subject/roles, select the approved job/variant and submit an offline request.
3. Open Saved reports and human review, inspect the persisted report/evidence/fingerprints/missing conditions, retrieve it again by ID and confirm it appears in the pending queue.
4. Add explicit ACCEPT/REJECT, comments and confirmation; verify persisted terminal status/history and unchanged engineering data. With an existing reader credential, verify decisions are disabled; invalid/revoked credentials or backend denial must remain failures.

These manual steps were documented, not executed. Real browser layout, keyboard/focus, remote TLS/session behavior and a live frontend/backend/MongoDB deployment remain unverified. Credential authentication retains the existing local static-registry limitations; older trusted-user APIs are not retroactively secured. UI credentials must use HTTPS for remote backends; no secret is stored in reports by the client.

The existing `/jobs` API returns at most 200 recent jobs, so the picker is limited to approved jobs in that response; report queue pages show up to 50 full reports with offset paging. Large-baseline UI performance is unverified. The HTTP timeout is 180 seconds; after a timeout, check saved reports before retrying because the backend may still finish. Persisted proposal IDs remain unsupported by the existing backend and no replacement store was invented. Next recommended task, only with approval, is manual browser acceptance; no further work started.

## Phase 4E prerequisite — Authenticated identity endpoint (2026-11-12)

**Status: Implemented and verified.** The existing authentication safely supports identity retrieval; no replacement authentication mechanism was needed. Starting working tree was clean. This resolves the identity-discovery API gap found during Phase 4E inspection; the Streamlit integration itself has not started in this task.

- Added read-only `GET /review/me`, with existing `ReviewPrincipal` response schema: `subject` and JSON-array `roles`. Returns only the principal resolved by existing `authenticated_review_user()` bearer authentication. Sets `Cache-Control: no-store`; does not initialize MongoDB, write audit/history or invoke an investigation.
- Retained existing 401 missing/invalid credential and 503 disabled/malformed credential configuration behavior. Query/body identity values cannot override the server-assigned principal; no override parameters or additional roles were introduced. The current model supports `engineering_reviewer` and `investigation_reader`, not an administrator role. Unsupported administrator configuration continues to fail closed under existing validation.
- Added 11 focused API cases covering both supported authenticated roles, missing/invalid/wrong-scheme credentials, absent/disabled/malformed configuration, exact response fields/no token/hash/other-registry-entry disclosure, attempted identity/role overrides, no database access and unsupported administrator configuration.
- Actual verification using `.\.venv\Scripts\python.exe`: `-m pytest tests/unit/test_review_identity.py tests/unit/test_investigation_review.py tests/unit/test_investigation_api.py -q --basetemp=.pytest_tmp/review-identity -p no:cacheprovider --tb=short` — **56 passed in 22.81 seconds** (11 identity cases plus 45 existing review/investigation API regressions). `-m ruff check app/api.py tests/unit/test_review_identity.py` — **passed**. `-m mypy app/api.py app/review_auth.py` — **success, two source files**.
- Exact files: created `tests/unit/test_review_identity.py`; modified `app/api.py`, `README.md`, `PROJECT_PROGRESS.md`. `app/review_auth.py` was inspected/type-checked but not modified. Review decision contracts/roles, ACCEPT/REJECT semantics, audit history, investigation execution, baseline integrity, persistence and dependencies were unchanged.
- No live LLM/external API calls, real MongoDB tests, full unit suite, commit or push. Existing authentication is still a local static-credential boundary, not production SSO/MFA or per-job authorization. Phase 4E UI integration remains a separately scoped next task; no dashboard work performed.

## Focused investigation identification fix (2026-11-12)

- Fixed report identification omitting successful component/variant lookups when extraction supplied no identifiers. Successful lookup evidence now contributes only when its complete record matches the authoritative `tools.by_id` entry, its ID matches the tool argument and variant lookups return actual variants. Final classification uses the canonical record kind. Failed/unknown/mismatched records do not add identities; existing extracted identifiers and valid impact identities remain supported.
- Changed in this task: `app/investigation.py`, `tests/unit/test_investigation.py`, `PROJECT_PROGRESS.md`. Preserved all preceding uncommitted reliability changes. README was not changed in this task because this corrects an existing reporting capability rather than introducing a public feature.
- Added ten regression cases covering successful component/variant lookup with empty extraction (including validated synthesis), generic component lookup of an actual variant, missing and failed existing-record lookups, mismatched kind/ID/content/tool binding, and retained extracted identifiers.
- Final verification using `.\.venv\Scripts\python.exe`: `-m pytest tests/unit/test_investigation.py tests/unit/test_investigation_llm.py tests/unit/test_investigation_reliability.py -q --basetemp=.pytest_tmp/identified-lookup-final -p no:cacheprovider --tb=short` — **97 passed in 9.36 seconds**. `-m ruff check app/investigation.py tests/unit/test_investigation.py` — **passed**. `-m mypy app/investigation.py` — **success, one source file**.
- No LLM prompt/provider, evaluation, API, fingerprint, migration or persistence contract changes. No live Groq test, external API call, commit or push. Live verification remains outside this focused fix; no new live result is claimed.

## Phase 4D reliability hardening (2026-11-12)

**Status: Focused hardening implemented and locally verified. No new phase or architecture was introduced. Live Groq functionality remains unverified.** Starting working tree was clean. Inspected the five requested investigation/evaluation/test files and the installed ChatOpenAI structured-output signature. Only boolean environment/file-presence metadata was checked: model, key, endpoint and live opt-in were absent; no local `.env` file was present. No secrets were printed and no live provider test/evaluation was executed.

### Root causes found

- Deduplication compared complete serialized argument dictionaries, including bounds irrelevant to lookup results. Equivalent impact/provenance operations and already-retrieved twin fingerprints were not recognized as redundant. Missing identifiers and transient tool failures were reduced to exception classes, so later distinct calls against the same unavailable entity were not suppressed.
- Planner context had the argument schema but no explicit tool-purpose contract or attempted-outcome/unresolved-target summary. Completion checks counted attempted tool names, including failed calls, and did not explicitly surface requested targets lacking successful evidence.
- Empty decisions already routed directly to finalization. They were **not** demonstrated to cause extra planning loops; preserved that route and added explicit tests. Incomplete planner output could default an absent `calls` field to an empty list; the LLM wrapper now rejects that malformed case while accepting explicit `calls=[]`.
- Installed ChatOpenAI defaults to `json_schema`; the existing adapter did not explicitly choose a method for compatible endpoints. Provider/model structured-output support can differ. No Groq model/configuration or live error trace was available to establish a model-specific cause. Local diagnostics only exposed exception class, and synthesis asked the model to invent pointer strings without a supplied list of valid candidates. Strict rejection of nonexistent citations was correct behavior and remains intact.
- Evaluation used empty-set subset checks for missing targets, defaulted most understanding/incompatibility checks to true, counted failed calls as obtained tools, marked absent reasoning and absent aggregate traceability true, and conflated permissible extra retrieval with unnecessary calls. Tool names alone could pass despite the wrong entity, and citation IDs were checked without verifying their associated content.

### Implementation

- Internal graph state now retains attempted calls/status/outcome/evidence IDs and definitive unavailable entities. Semantic signatures ignore lookup-irrelevant bounds, alias equivalent impact/provenance calls and valid variant/component lookups, and suppress fingerprint reads after successful twin construction. Existing evidence objects/IDs remain the authoritative executed-call record.
- Added a specific missing-identifier outcome with stable code/entity/nonretryable metadata. It blocks subsequent queued and planned tools for that entity, including a missing comparison operand. Other tool failures remain distinct; transient timeout/connection failures do not poison entity availability. Identical calls are still suppressed rather than automatically retried.
- Planning receives purpose descriptions, extracted needs, attempt outcomes, unresolved/unavailable targets and budget. Offline planning uses the same semantic suppression rules so a filtered duplicate cannot hide later useful work. Empty or fully suppressed plans terminate gracefully. Unsuccessfully investigated targets remain missing evidence; requested-tool completion uses successful results and equivalent evidence capabilities.
- Added configurable structured-output protocol, defaulting to `function_calling` for compatible/Groq endpoints and `json_schema` otherwise. Supports explicit `json_mode` without changing provider transport, dependencies or public request models. Structured envelopes are parsed without reporting raw provider messages; malformed/incomplete output remains partial.
- Sanitized diagnostics retain stage, exception class, safe HTTP status, allowlisted provider codes and Pydantic error types, without inputs, validation messages, generated text, credentials or authorization headers. Synthesis receives actual candidate citations validated against existing results; returned citations still pass the unchanged strict validator. No grounding or incompatibility requirement was weakened.
- Corrected all six evaluation cases. Required and optional tools differ; successful results must address the expected entity; impact checks require actual expected exposure. Missing-target success requires explicit safe abstention and missing evidence. Redundant calls and irrelevant calls have separate counters; missing/inapplicable metrics are null. Missing reasoning is not grounded. Aggregated paths/findings must match cited tool-result content. The evaluation remains a narrow synthetic contract suite, not model accuracy measurement.

### Actual verification

All commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Existing investigation/synthesis checkpoint | `-m pytest tests/unit/test_investigation.py tests/unit/test_investigation_llm.py -q --basetemp=.pytest_tmp/reliability -p no:cacheprovider --tb=short` | **68 passed in 9.60 seconds** |
| Initial added reliability cases | `-m pytest tests/unit/test_investigation_reliability.py -q --basetemp=.pytest_tmp/reliability-new -p no:cacheprovider --tb=short` | **15 passed in 8.89 seconds**; four additional target/metric/malformed-response cases were subsequently included below |
| Final regression checkpoint | `-m pytest tests/unit/test_investigation_reliability.py tests/unit/test_investigation.py tests/unit/test_investigation_llm.py tests/unit/test_investigation_api.py tests/unit/test_investigation_review.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_what_if.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py -q --basetemp=.pytest_tmp/reliability-final -p no:cacheprovider --tb=short` | **303 passed in 21.08 seconds**, including **19 new reliability cases** |
| Final variant-alias type-validation adjustment | `-m pytest tests/unit/test_investigation_reliability.py -k semantic_aliases -q --basetemp=.pytest_tmp/reliability-alias -p no:cacheprovider --tb=short` | **1 passed, 18 deselected in 3.27 seconds**; no new combined regression count claimed |
| Ruff | `-m ruff check app/investigation.py app/investigation_evaluation.py tests/unit/test_investigation_reliability.py tests/unit/test_investigation.py tests/unit/test_investigation_llm.py` | **Passed** |
| Scoped Mypy | `-m mypy app/investigation.py app/investigation_evaluation.py` | **Success, two source modules** |

- An intermediate broader checkpoint passed 299 tests in 19.54 seconds; further target-aware metric/unresolved-target cases justified the final 303-test run. Initial line-length/type-annotation issues were corrected. No test was deleted/disabled and strict citation rejection regressions passed.
- Corrected offline evaluation was executed after the final metric changes: **6/6 passed, 0 redundant calls, 0 irrelevant calls, 0 reasoning cases evaluated**. Grounding is null for all offline cases. Missing-target `required_tools_obtained` is null and `abstention_correct=true`. This establishes neither live LLM accuracy nor a live grounding/hallucination rate.
- Tests exercise definitive misses across different tools, lookup-bound variation, impact/provenance equivalence, twin/fingerprint deduplication, explicit empty plans, successful stopping, transient versus missing outcomes, verification/fingerprint/impact selection, raw structured parse failures, sanitized provider diagnostics, real citation candidates, invalid/misclassified citations, incorrect targets, forged trace content, wrong-type alias validation and metric non-vacuity.
- Selected regressions cover authoritative baseline loading, immutable report serialization/digests, authenticated atomic review, source reconciliation/promotion, mechanical rules, what-if isolation and exact legacy twin fingerprints. No full unit suite, MongoDB integration, browser, OTA Verifier check, or live Groq test/evaluation was run for this focused task. Existing live test was inspected and left unchanged; no live run was attempted because configuration was absent.

### Exact files changed and Git status

- Created: `tests/unit/test_investigation_reliability.py`.
- Modified: `app/investigation.py`, `app/investigation_evaluation.py`, `tests/unit/test_investigation.py`, `tests/unit/test_investigation_llm.py`, `README.md`, `PROJECT_PROGRESS.md`.
- Existing SDK mocks were adapted to explicit structured-output keyword arguments and valid typed replies; no engineering assertion was weakened. OTA Verifier, engineering/migration rules, twin fingerprint/serialization contracts, API contracts, baseline immutability, review authorization/decisions, persistence contracts, dependencies and CI were unchanged. No commit or push performed.

### Remaining limitations

- Groq model-specific protocol support, response quality and live reliability remain unverified. Configuration is absent, so the authorized once-after-tests live smoke condition was not met. No live evaluation success is claimed.
- Semantic suppression covers known equivalent operations, not every mathematically derivable result; distinct traversal bounds may change evidence and remain distinct. There is no automatic transient-tool retry or new global wall-clock/cancellation mechanism. Existing request timeouts and execution budgets remain.
- Citation candidates are bounded suggestions, not a relaxed allowlist or proof of complete engineering reasoning. Unavailable/unsupported synthesis still produces partial reports. Offline parser remains conservative; live model tool-selection quality is not measured by the six-case contract suite.
- No major architectural change was required and no next phase/task was started. Future live verification must remain opt-in and preserve current evidence and human-review boundaries.


## Phase 4D — LLM Integration and Grounded Agentic Reasoning (2026-11-12)

**Status: Implementation verified offline/with mocked providers; live-provider acceptance remains pending. Do not treat this as verified live LLM functionality.** The current session had no configured `OPENAI_API_KEY`, `AUTOPLM_LLM_MODEL`, endpoint override or live opt-in. Only boolean configuration-presence metadata was inspected; no credential values were printed. Starting working tree was clean.

### Implemented architecture and decisions

- Extended the existing Phase 4A LangGraph; did not create a second orchestrator or duplicate engineering tools. Existing extraction/planning/tool/review/finalization routes remain, with a final bounded synthesis node when the provider supports it. Offline and older mocked providers retain their behavior and output shape.
- Reused the existing `ChatOpenAI` integration. Supported transport selectors are `AUTOPLM_LLM_PROVIDER=openai` (default) and `openai_compatible` (requires existing base URL). Existing model/key/base-URL environment configuration remains. Added bounded timeout (default 45 seconds, range 1–120), SDK retries (default 1, range 0–2), and output-token cap (default 2,048, range 128–8,192). No additional provider SDK/dependency was added.
- Planner context now includes actual tool schema, remaining budget and explicit proposal availability. Calls still use the existing typed allowlist/argument validation, duplicate suppression, bounded traversal and conditional follow-up. No arbitrary Python/database/write/approval/publication tool is available.
- Added structured `EvidenceCitation`, `EvidenceSummary` and `GroundedConclusion` models. LLM synthesis selects evidence IDs, JSON pointers and categories; server validation checks actual retrieved values and allowed semantic scopes. Rendered statements are exact cited deterministic data, not unrestricted LLM engineering prose. Exposure cannot be relabelled as a deterministic incompatibility finding. Empty/malformed summaries, nonexistent IDs/pointers and unsupported classifications become explicit partial/rejected reasoning without invented conclusions.
- Categories distinguish retrieved record facts, potential exposure, deterministic findings, actual configuration differences and unknown evidence. `reasoning_status` records validated/unavailable/rejected synthesis; `validated` only means citation checks passed, not engineering approval or completeness. Original tool evidence/findings, recommendation-only human-review semantics and all safety gates remain unchanged.
- Added optional summary forwarding in Phase 4B's existing context-provider adapter, preserving authoritative baseline/source rechecks. Legacy/offline serialization omits unused new fields so existing stored snapshots/report digests remain stable. Added a test that a nonempty grounded report persists, retrieves and accepts recommendation review through Phase 4C without changing baseline records.
- Failure handling redacts exception messages to classes for missing configuration, provider outage, timeout/rate limit, malformed extraction/planning/synthesis and invalid tool plans. SDK retries remain bounded. Explicitly choosing offline mode after failure is supported; no hidden automatic fallback or fabricated live results. There is no total wall-time kill switch for CPU tools.

### Reproducible evaluation

- Created `app/investigation_evaluation.py`, using `generate(1, seed=42)` and six declared cases: lookup, verification, variant fingerprint, impact/product-structure follow-up, missing target and revision-incompatible software.
- Case checks cover expected tools/request targeting, unnecessary calls, evidence-ID traceability, validated synthesis where present, missing-evidence handling, execution bounds, deterministic incompatibility detection and unchanged baseline. This is a small synthetic contract suite, not an LLM accuracy benchmark.
- Executed `-m app.investigation_evaluation`: **6/6 offline cases passed**, **0 unnecessary tool calls**, **0 unsupported conclusion cases emitted**. All offline cases have `reasoning_status=not_requested`; the zero count does not measure an LLM hallucination rate. Mocked synthesis tests separately verify rejection of unsupported claims.
- Added `tests/live/test_investigation_live.py`: skipped unless `AUTOPLM_RUN_LIVE_INVESTIGATION=1`; opting in also requires configured model/key. CLI `--live` uses the same explicit flag. No live provider call occurred. Normal CI requires neither credentials nor network for these tests.

### Actual verification

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| New focused provider/synthesis checks and opt-in smoke | `-m pytest tests/unit/test_investigation_llm.py tests/live/test_investigation_live.py -q --basetemp=.pytest_tmp/llm-investigation -p no:cacheprovider --tb=short` | **34 passed, 1 skipped in 8.52 seconds** |
| Relevant regression checkpoint | `-m pytest tests/unit/test_investigation_llm.py tests/unit/test_investigation_review.py tests/unit/test_investigation_api.py tests/unit/test_investigation.py tests/unit/test_what_if.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py tests/unit/test_api_benchmark.py tests/live/test_investigation_live.py -q --basetemp=.pytest_tmp/llm-regression -p no:cacheprovider --tb=short` | **285 passed, 1 skipped in 19.65 seconds** |
| Two added classification/persistence bindings | `-m pytest tests/unit/test_investigation_llm.py -k 'real_exposure or survives_persistence' -q --basetemp=.pytest_tmp/llm-review-binding -p no:cacheprovider --tb=short` | **2 passed, 34 deselected in 5.42 seconds** |
| Real MongoDB regressions | `-m pytest tests/integration/test_mongodb.py -q --basetemp=.pytest_tmp/llm-mongodb -p no:cacheprovider --tb=short` with explicit `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` | **11 passed in 16.48 seconds** |
| Ruff | `-m ruff check app/investigation.py app/investigation_service.py app/investigation_evaluation.py tests/unit/test_investigation_llm.py tests/live/test_investigation_live.py` | **Passed**, including after the two added tests |
| Scoped Mypy | `-m mypy app/investigation.py app/investigation_service.py app/investigation_evaluation.py` | **Success, three source modules** |

- The 36 new unit cases were verified across the 34-case focused/regression checkpoints and two additional targeted cases; no combined 36-case timing is claimed. Initial lint line-length and evaluation mode typing issues were corrected. No failing test was removed or disabled. The live skip is intentional and separately documented.
- Actual mocked SDK route: natural-language braking exposure → structured entity extraction → component retrieval → impact → BOM relationship follow-up selected from impact paths → verification → citation synthesis. It produced exact recorded revision evidence and potential-exposure evidence, with the baseline unchanged.
- Tests cover provider configuration/compatible endpoint settings, malformed output, dynamic routing, invalid/unauthorized tools, duplicate suppression, budgets, outage/timeout/rate-limit failure classes, unknown citations, exposure misclassification, exact deterministic findings, explicit offline recovery, authoritative summary forwarding and review persistence/digests.
- Existing regressions retain exact legacy ECU fingerprints, migration/promotion safeguards, authoritative loading, isolated what-if execution and authenticated/atomic human review. Real MongoDB tests are regression checks, not live LLM execution. No complete unit suite, dashboard/browser or live-provider performance/accuracy run was performed.

### Exact files changed and Git status

- Created: `app/investigation_evaluation.py`, `tests/unit/test_investigation_llm.py`, `tests/live/test_investigation_live.py`.
- Modified: `app/investigation.py`, `app/investigation_service.py`, `README.md`, `PROJECT_PROGRESS.md`.
- Existing tools, engineering calculations, review authorization/audit, API contracts, repository, migration, UI, dependencies and CI were unchanged. No commit or push performed.

### Limitations and next recommended step

- Live functionality is wired but unverified: no configured model/key was available. No measured LLM accuracy, latency, provider reliability or vendor compatibility is claimed. Configured endpoints/models must support the client's structured-output protocol and settings.
- Final synthesis deliberately uses constrained citations and server-rendered facts. It does not provide unrestricted narrative engineering reasoning, invent physical-fit rules or turn the absence of findings into safety approval. Planner rationale remains unverified planning text, not authoritative engineering evidence.
- Provider timeouts/retries bound individual requests; extraction and synthesis are additional provider calls beyond planning. There is no hard whole-investigation wall-time deadline, context-size truncation policy or CPU-tool cancellation. Large-context/output limits remain provider-dependent and unbenchmarked.
- Fallback is explicit offline selection, not automatic recovery to offline results. Malformed structured responses produce partial reports rather than a new repair loop. The six-case evaluation is intentionally narrow; real-model evaluation and broader adversarial coverage remain future work.
- Next recommended approved task: provision a model/key securely and run the opt-in live smoke and synthetic live evaluation, inspect grounding/tool selection and document actual outcomes before claiming live acceptance or building the complete Streamlit investigation/review interface. No next task started.


## Phase 4C — Human-in-the-Loop Engineering Review (2026-11-12)

**Status: Implemented and verified with focused/unit regressions and real MongoDB. Local credential authorization only; production authentication is not claimed.** This follows the user's current Phase 4C scope of persistent review APIs, superseding earlier planning references that assumed Phase 4C would deliver a complete Streamlit interface. No UI was implemented. Starting working tree was clean.

### Implementation and architectural decisions

- Inspected existing investigation/API/repository and legacy audit/approval paths. No authenticated reviewer identity existed; legacy actor names are freely supplied annotations. Preserved those existing interfaces and added a fail-closed boundary specifically for the new review APIs.
- Added `ReviewPrincipal` and server-controlled `AUTOPLM_REVIEW_CREDENTIALS`: JSON mapping lowercase SHA-256 bearer-secret digests to subjects and allowed roles. Credential possession is checked with constant-time digest comparison. No reviewer field is accepted in decision bodies. Missing/unknown credentials return 401, a reader without reviewer role receives 403 on decisions, and disabled/malformed configuration returns 503. Registry roles/subjects are validated; malformed/empty subjects fail closed.
- New report APIs authenticate before accessing their service dependency. `engineering_reviewer` permits decisions; `investigation_reader` permits create/read/list/history only. This is static local credential authentication, not SSO/OIDC, MFA, expiry, per-job permissions or a production identity service. Existing legacy approval endpoints are not retroactively secured.
- Created `InvestigationReviews` with typed stored-report, decision, input, queue and history models. New report creation invokes existing Phase 4B authoritative loading and Phase 4A investigation, rather than accepting client-supplied report content or duplicating engineering logic. Persists exact baseline context/digest/fingerprint/provenance, request/input, evidence, execution history, findings, recommendations, uncertainties, creator and UTC time. Partial/limited investigations can be reviewed with their original evidence status preserved.
- New `investigation_reports` collection uses the existing Repository connection with an index over review status/creation time. Existing MongoDB `_id` uniqueness identifies each report. A content digest binds the input and complete response; reads reject mismatched content/history identity/baseline bindings.
- One atomic `find_one_and_update` matches pending status, the report digest and empty history; it sets accepted/rejected and appends the complete terminal decision in the same document. Exactly one concurrent decision can win. No ordinary report/decision edit, delete or reopen endpoint exists. Duplicate/conflicting decisions return 409 and preserve original history.
- Decision identity comes from authenticated principal; explicit ACCEPT/REJECT and nonblank comments are mandatory. Stored decision includes ID, investigation ID, reviewer, comments, UTC timestamp, baseline fingerprint, report digest and audit event ID. The immutable original report retains its original human-review flag; the outer review status reflects the actual review.
- Reused `Repository.audit()` and existing `audit_events` for the central decision mirror, adding an optional event ID while preserving existing callers. Atomic embedded history is the durable decision record; an audit-mirror failure leaves the decision intact and returns `audit_mirrored=false`. No unsafe cross-document rollback or reliance on MongoDB transactions was introduced. Automatic audit-mirror repair is not implemented.
- ACCEPT is recommendation acceptance for further consideration only. It does not validate/approve an engineering change, modify any approved record, promote a job or publish a what-if configuration. Historical reports stay bound to the investigated baseline; accepting a historical recommendation does not authorize its application to changed product data.

### New API contracts

- `POST /jobs/{job_id}/investigation-reports`: authenticated creation, same `InvestigationInput`, 201 `StoredInvestigation`.
- `GET /investigation-reports`: authenticated typed queue; pending default; `review_status=pending|accepted|rejected|all`; bounded `limit`/`offset`.
- `GET /investigation-reports/{id}`: authenticated immutable report retrieval.
- `GET /investigation-reports/{id}/decisions`: authenticated `ReviewHistory` including audit mirror status.
- `POST /investigation-reports/{id}/decisions`: reviewer-only `ReviewInput` (ACCEPT/REJECT plus comments), returning `ReviewHistory`.
- Original Phase 4B read-only investigation endpoint and all previous API contracts remain unchanged. New route failures sanitize execution/database messages; report integrity conflicts are 409, missing reports 404, malformed inputs 422.

### Actual verification

All commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Focused review | `-m pytest tests/unit/test_investigation_review.py -q --basetemp=.pytest_tmp/review -p no:cacheprovider --tb=short` | **22 passed in 4.87 seconds** |
| Relevant unit regressions | `-m pytest tests/unit/test_investigation_review.py tests/unit/test_investigation_api.py tests/unit/test_investigation.py tests/unit/test_what_if.py tests/unit/test_migration.py tests/unit/test_engineering.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py tests/unit/test_api_benchmark.py -q --basetemp=.pytest_tmp/review-regression -p no:cacheprovider --tb=short` | **251 passed in 17.68 seconds** |
| Real MongoDB | `-m pytest tests/integration/test_mongodb.py -q --basetemp=.pytest_tmp/review-mongodb -p no:cacheprovider --tb=short` with explicit `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` | **11 passed in 22.75 seconds** |
| Ruff | `-m ruff check app/review_auth.py app/investigation_review.py app/api.py app/repository.py tests/unit/test_investigation_review.py tests/integration/test_mongodb.py` | **Passed** |
| Scoped Mypy | `-m mypy app/review_auth.py app/investigation_review.py app/api.py app/repository.py` | **Success, four source modules** |

- Review tests cover durable content/queue/retrieval, accept/reject, authenticated versus caller-supplied identity, reader denial, missing/invalid authorization, missing comments/invalid decisions, duplicate and concurrent conflicting submissions, audit history/mirror failure, report tampering, unsupported edit/delete methods, pagination validation, baseline binding and unchanged engineering collections/jobs.
- Three new real MongoDB cases cover accept/reject persistence (retrieved after rebuilding the repository/service) and concurrent conflicting decisions with exactly one winner. Existing real migration, integrity and read-only investigation cases also passed. Integration uses existing random isolated `autoplm_test_*` fixtures.
- No engineering logic, fingerprint or promotion gate was modified. Full unit suite, dashboard/browser, benchmark experiment and live LLM checks were not run. Running API benchmark unit tests does not claim new benchmark measurements.

### Exact files changed and Git status

- Created: `app/review_auth.py`, `app/investigation_review.py`, `tests/unit/test_investigation_review.py`.
- Modified: `app/api.py`, `app/repository.py`, `tests/integration/test_mongodb.py`, `README.md`, `PROJECT_PROGRESS.md`.
- No new dependency, complete Streamlit review interface, engineering change publication, CI change, commit or push.

### Limitations and remaining work

- Static server-provisioned bearer registry is deliberately disabled by default. Production authentication, token expiry/rotation management, MFA, per-job authorization and protection of legacy trusted-user endpoints require a separate security scope. Use high-entropy secrets; token digests are configuration, never dataset fields.
- Decisions are terminal; corrections require a new investigation, retaining historical reports/decisions. No silent overwrites or reopen path exists. Canonical embedded history survives central audit-mirror failure, but reconciliation/repair of a missing mirror requires future operator tooling.
- Report digests are integrity checks, not signatures; database administrators can edit records. No WORM or regulatory compliance claim. Reports remain subject to MongoDB document-size limits; large-report storage/performance has not been assessed. Queue pagination is bounded but returns complete reports.
- Snapshot revalidation remains Phase 4B's observed-change check, not a distributed transaction. Reviews bind to historical baseline facts and do not reapprove current engineering state. Production/live LLM quality remains unverified.
- Next recommended approved scope: complete Streamlit investigation/review interface using these APIs, prominently showing credential boundary, evidence/uncertainties, recommendation-only acceptance and audit-mirror status. Production identity integration and mirror recovery need separate approval. No next task started.


## Phase 4B — Authoritative Baseline Loading and Read-only Investigation API (2026-11-12)

**Status: Implemented and verified with focused unit, relevant regression and real MongoDB tests.** This entry supersedes historical statements that investigation baseline/API integration is missing. Live LLM execution and Phase 4C UI remain outside this completion claim. Starting working tree was clean.

### Architecture and exact implementation

- Added `InvestigationService` as a read-only adapter, leaving repository, migration service, Phase 4A graph and engineering modules unchanged. Uses existing `approved_records`, `source` and `job` interfaces; no repository/index/collection behavior changed.
- Requires a committed approved publication. Verifies publication/source integrity, Dataset schemas, unique identities and normalized source equality before investigation. Missing/empty/unapproved publications never fall back to staging or synthetic fixtures. Selected variants and optional components must exist, with explicit component membership in the selected twin.
- Uses the existing graph to reject structural diagnostics (missing, ambiguous, unsupported references, cycles or inconsistent BOM context). Symbolic `UNASSESSED_RELATIONSHIP` diagnostics are retained for review rather than invented engineering conclusions.
- Loads the full approved job snapshot to retain cross-variant/shared dependency evidence. Selected twin context identifies platform, ECUs/software, electronic BOMs and change records, mechanical BOMs, assemblies and parts. The selected variant is context, not an access-control boundary. Source ordering preserves legacy twin list serialization; fingerprint is checked against a source-derived twin and optional caller expectation.
- Returns typed baseline context with job/baseline IDs, publication digest, normalized baseline digest, twin fingerprint, associated IDs, record/source/schema/SHA-256 provenance and diagnostics. Rechecks authoritative source/publication/context after execution to reject changes observed during investigation.
- Added `POST /jobs/{job_id}/investigations`, validated by `InvestigationInput` and `InvestigationResponse`, with natural-language request, required variant, optional component/proposal ID, optional expected fingerprint, offline/LLM mode and bounded steps. A provider adapter adds explicit context to extraction while preserving the original request. Calls the existing Phase 4A graph; no duplicate investigation engine.
- Errors: 404 missing job/variant/component; 409 unapproved/incomplete/tampered/inconsistent baseline, fingerprint or applicability conflict and observed baseline changes; 422 invalid request/unsupported persisted proposal lookup; 503 database failures; sanitized 500 unexpected execution failures. Incomplete evidence/provider failures remain HTTP 200 partial reports with human review required.
- No writes to engineering records, migration jobs, audit events, proposals or report collections. No approval, promotion or publication action. Repository/service initialization conventions are unchanged; no new indexes or persistence were introduced.
- No existing authoritative proposal store exists: optional `proposal_id` explicitly returns 422 `proposal_store_unavailable`. It never reads migration repair records as engineering change proposals. Existing isolated library what-if behavior remains intact, without claiming persisted proposal support.

### Actual verification

All commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Focused baseline/API | `-m pytest tests/unit/test_investigation_api.py -q --basetemp=.pytest_tmp/investigation-api -p no:cacheprovider --tb=short` | **23 passed in 7.44 seconds** |
| Relevant unit regressions | `-m pytest tests/unit/test_investigation_api.py tests/unit/test_investigation.py tests/unit/test_what_if.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py tests/unit/test_api_benchmark.py -q --basetemp=.pytest_tmp/authoritative-regression -p no:cacheprovider --tb=short` | **229 passed in 14.33 seconds** |
| Real MongoDB | `-m pytest tests/integration/test_mongodb.py -q --basetemp=.pytest_tmp/authoritative-mongodb -p no:cacheprovider --tb=short` with explicit `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` | **8 passed in 13.08 seconds** |
| Ruff | `-m ruff check app/investigation_service.py app/api.py tests/unit/test_investigation_api.py tests/integration/test_mongodb.py` | **Passed** |
| Scoped Mypy | `-m mypy app/investigation_service.py app/api.py` | **Success, two source files** |

- Unit coverage: authoritative baseline/provenance/fingerprint loading, endpoint response validation, context injection, mechanical parts/assemblies/BOMs, missing contexts, request validation, nonapproved/tampered/missing publications, recomputed manifest versus source expectations, inconsistent references, database/execution error redaction, missing provider configuration and changes during execution.
- Read-only enforcement compares all collection documents before/after successful and missing-provider investigations. Two new real MongoDB cases (source schemas A/B) exercise promotion during setup, then investigation and full database equality checks. Real integration uses existing random isolated `autoplm_test_*` fixtures; application databases are not used.
- Relevant regressions preserve Phase 4A, what-if isolation, graph traversal, mechanical/twin fingerprints, source preservation and promotion safeguards. No full unit suite, dashboard/live browser, live LLM or benchmark execution was performed; running the API benchmark unit file does not claim a new benchmark experiment.

### Exact files changed and Git status

- Created: `app/investigation_service.py`, `tests/unit/test_investigation_api.py`.
- Modified: `app/api.py`, `tests/integration/test_mongodb.py`, `README.md`, `PROJECT_PROGRESS.md`.
- No dependencies, repository behavior, engineering modules, migration rules, dashboard or CI changed. No commit or push performed.

### Limitations and next recommended phase

- Approved jobs only. Persisted proposal IDs, durable investigation reports and authentication/authorization remain unsupported. Existing prototype APIs are for trusted local callers; no production security claim is made.
- Source/publication equality and post-execution rechecks detect observed changes, but do not supply transactional snapshot isolation or stop administrators from modifying manifests/source data. Graph integrity checks are conservative across the full job, including references outside the selected variant.
- Live LLM availability/quality remains unverified. Existing graph bounds, unknown relationship semantics and synthetic verification date/rules remain unchanged. No fit, physical safety or automatic authorization is inferred.
- Next recommended approved phase: Phase 4C Streamlit investigation interface over this endpoint, retaining baseline/provenance visibility, partial/error states and human-review boundaries. Persistent proposal/report lifecycle and authentication require separately approved scope. No further task started.


## Phase 4A — Agentic Engineering Investigation Backend (2026-11-12)

**Status: Implemented and verified with offline/mocked providers and relevant regressions. Live LLM behavior is unverified.** This checkpoint supersedes earlier statements that all agentic engineering investigation remains future work. Only Phase 4A was implemented; no investigation UI, API or persistence was added. The starting working tree was clean.

### Implementation and architecture

- Created `app/investigation.py`, separate from the existing mapping/repair agents. Reused existing LangGraph, Pydantic and provider configuration conventions without altering prior agents or adding dependencies.
- Defined typed request extraction, tool arguments, planning decisions, tool evidence and final reports, plus a typed LangGraph state. Graph nodes perform intake, planning, tool execution, evidence/uncertainty review and finalization. Conditional routes execute only selected tools, revisit planning after results and stop when no new calls remain or budgets are exhausted.
- Ten structured tools: component lookup, variant lookup, BOM/assembly relationships, reverse dependency impact, provenance paths, twin construction, two-variant comparison, explicit-proposal what-if assessment, deterministic verification and SHA-256 twin fingerprint inspection. Mechanical structure uses the existing graph/twin/verifier implementations rather than a second mechanical rules engine.
- Offline extraction supports explicit IDs and conservative function/part-number descriptions. Planning follows request intent and adds assembly/BOM relationship retrieval when impact evidence identifies them. Multiple description matches remain candidates with an ambiguity warning. Unknown identifiers cannot become confirmed record facts. Missing target context, failed tools and unexecuted requested intents remain missing evidence.
- Optional LLM extraction/planning uses `AUTOPLM_LLM_MODEL`, optional `AUTOPLM_LLM_BASE_URL`, `OPENAI_API_KEY`, temperature 0, 45-second timeout and one retry, consistent with existing provider conventions. Structured outputs are validated. Initialization/extraction/planning failures become partial reports; errors expose exception classes rather than provider messages/credentials. No live provider call was made.
- The engine suppresses duplicate tool requests, supports 1–30 tool executions/planning rounds (default 12), retains existing per-traversal depth/entity bounds and caps graph recursion accordingly. Reports distinguish `complete`, `partial` and `limit_reached`; none means engineering approval. Human review is always required.
- Reports preserve the original request, targets, plans/rationales, executed steps, invoked tools, numbered raw evidence, affected entities, provenance paths, verification findings, baseline digest/fingerprints, missing evidence, uncertainties and recommendations. Aggregated findings/paths cite actual evidence IDs. Provider planning text is planning rationale, not independently verified engineering evidence.
- Baselines and provider inputs are detached copies. Duplicate baseline identities fail closed. What-if tools accept only an explicit typed proposal and reuse stale-digest detection and isolated execution. No database writes, promotion/publication tools or autonomous approvals exist.

### Actual verification

All commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Focused investigation checkpoint | `-m pytest tests/unit/test_investigation.py -q --basetemp=.pytest_tmp/investigation-final -p no:cacheprovider --tb=short` | **27 passed in 4.72 seconds** |
| Final relevant regression, including five added investigation cases | `-m pytest tests/unit/test_investigation.py tests/unit/test_what_if.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py tests/unit/test_mapping_workflow.py tests/unit/test_domain_mapping.py tests/unit/test_source_adapters.py tests/unit/test_traceability.py -q --basetemp=.pytest_tmp/investigation-regression -p no:cacheprovider --tb=short` | **241 passed in 7.86 seconds**, including **32 investigation cases** |
| Ruff | `-m ruff check app/investigation.py tests/unit/test_investigation.py` | **Passed** |
| Scoped Mypy | `-m mypy app/investigation.py` | **Success, one source file** |

- Coverage: extraction/state, lookup-only routing, conditional mechanical follow-up, validated tools, two-variant comparison/fingerprints, provenance citations, ambiguous/missing evidence, provider and tool failures, missing credentials, mocked provider configuration, execution limits, early stop, duplicate suppression, immutable provider evidence/baseline records, what-if findings and stale proposals, and deterministic offline reports.
- Initial test collection failed because pytest reserves the parameter name `request`; renamed the test parameter. Corrected initial static line lengths and ensured LangGraph node names do not conflict with state keys. No tests were removed or disabled.
- Executed README's offline example against `generate(1)`: request `Investigate impact and verify F0000-brake` invoked `component`, `impact`, `verify`, `relationships`, with evidence IDs `E001`–`E004`. Potentially affected records include both variants and the BOM, plus two scoped implicit assemblies. Zero verification findings; `partial` status preserves unassessed graph evidence rather than implying approval.
- Existing regression tests preserve migration source reconciliation, promotion gates, Phase 3C isolation, mechanical rules, dependency traversal and exact legacy ECU fingerprints. No full unit suite, real MongoDB, live LLM, dashboard or benchmark run was performed. Persistence and UI were not modified.

### Exact files changed and Git status

- Created: `app/investigation.py`, `tests/unit/test_investigation.py`.
- Modified: `README.md`, `PROJECT_PROGRESS.md`.
- Existing production modules/tests, UI, API, persistence, CI and dependencies were unchanged. No commit or push performed.

### Limitations and remaining Phase 4 work

- Library/backend only: no investigation endpoint, job-backed baseline retrieval, durable report storage, authenticated investigator/reviewer or Phase 4C UI. Callers must provide the authoritative snapshot; its digest identifies content but does not authenticate approval or prove it remains current in an external database.
- Offline extraction is conservative keyword/identifier matching, not unrestricted language understanding. LLM planning uses bounded validated tool requests, but real-provider planning quality, availability and latency remain unverified. Large snapshots/tool outputs have not been performance-tested; bounds limit calls/traversals, not total output bytes or deterministic-tool wall time.
- Reports expose dataset-wide graph diagnostics as unresolved evidence; some may be outside a narrowly requested component. Mechanical fit/strength, real vehicle safety and unsupported relationships remain unknown. Verification keeps existing synthetic rules and default date 2025-06-01. Cross-variant comparison is descriptive; original/proposed comparisons require an explicit what-if proposal.
- Recommended next approved scope: define a read-only investigation API/service adapter with authoritative baseline loading, authentication and report lifecycle requirements before Phase 4C UI integration. No subsequent phase or dashboard work started.


## Dashboard presentation redesign (2026-11-12)

**Status: Implemented and verified with focused AppTest/static checks. Browser visual acceptance remains unverified.** Existing uncommitted Phase 3D work was preserved; no engineering-domain or backend behavior changed in this redesign.

### Changes and preserved functionality

- Added native Streamlit light-theme defaults (`#F5F7FA` main background, white secondary background, navy text and professional blue accent) and centralized dashboard CSS. Removed conflicting navy-background/light-heading inline rules and switched configuration charts to Plotly's white template. Shared styling covers text, captions, labels, inputs, primary/secondary buttons, notifications, expanders, tables, metrics, focus states and navigation. Primary-button text explicitly remains white against blue.
- Added a branded automotive engineering header, sidebar identity and readable active/hover states. Native navigation labels and all nine workspace choices remain unchanged. Material icons are used for supported buttons and the application icon.
- Reorganized the same six backend-derived overview metrics into two rows of three cards, retained the job register, and added working shortcuts to Migration, Interactive 2D Vehicle and Agent Review Queue. No synthetic metrics or engineering conclusions were added.
- Restyled the vehicle SVG with a white canvas, light structure, navy labels, blue selection outline and muted status colors. Preserved record IDs, all click/keyboard event wiring and state semantics. The iframe uses bounded scrolling and a minimum diagram width so dense diagrams do not shrink into unreadable text.
- Reorganized the vehicle workspace into a wide schematic and bordered component inspector with separate original/proposed revision cards and a colored text legend. Proposal JSON import is collapsible; selection, proposal import/selection, original/proposed views, reset, findings, record evidence and report export remain available. Responsive CSS wraps columns on narrow screens.
- All migration, compatibility, digital twin, simulation, agent review, benchmark and audit workflows retain their controls and API integration. Only presentation code/theme settings and focused UI assertions changed; no engineering rules, fingerprints, dependency analysis or what-if calculations changed. No new dependency was added.

### Actual verification

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Result |
|---|---|---|
| Focused UI regression | `-m pytest tests/unit/test_dashboard.py tests/unit/test_vehicle.py -q --basetemp=.pytest_tmp/light-dashboard -p no:cacheprovider --tb=short` | **18 passed in 33.32 seconds** |
| Added overview shortcut/actual job-count assertion | `-m pytest tests/unit/test_dashboard.py -k Overview -q --basetemp=.pytest_tmp/light-navigation -p no:cacheprovider --tb=short` | **1 passed, 8 deselected in 6.82 seconds** |
| Ruff | `-m ruff check dashboard tests/unit/test_vehicle.py tests/unit/test_dashboard.py` | **Passed** |
| Scoped Mypy | `-m mypy dashboard/app.py dashboard/vehicle.py dashboard/vehicle_workspace.py` | **Success, three source files** |

The focused run exercises all nine workspaces, migration generation/start and simulation controls; vehicle tests cover actual record mapping, proposal selection, revision/impact states, original/proposed switching, reset and simulated SVG selection. The existing selected-marker assertion was updated to the new blue outline. The additional overview check verifies the real fixture job count and successful shortcut navigation. No full unit suite, engineering-only suite, MongoDB or benchmark run was needed for these presentation changes.

### Exact files changed in this redesign

- Created: `.streamlit/config.toml`, `dashboard/theme.css`.
- Modified: `dashboard/app.py`, `dashboard/vehicle.py` (SVG palette only), `dashboard/vehicle_workspace.py` (layout only), `dashboard/vehicle_component/index.html` (styling/frame sizing only), `tests/unit/test_dashboard.py`, `tests/unit/test_vehicle.py`, `README.md`, `PROJECT_PROGRESS.md`.
- Previously uncommitted Phase 3D files and edits remain present. No commit or push performed.

### Limitations and next step

- AppTest validates workflows, not rendered CSS contrast, actual browser pointer/keyboard dispatch, mobile breakpoints or screenshot appearance. Those remain unverified; no WCAG conformance or live-browser acceptance is claimed.
- CSS uses Streamlit test IDs/BaseWeb selectors and modern `:has()` support; future framework changes may require selector maintenance. Native theme defaults require launch from the project root. Wide diagrams intentionally scroll on small screens.
- Next recommended step: live-browser desktop/mobile acceptance, including notification/input contrast, sidebar active/focus states and SVG scrolling/selection. Persistent proposals, authentication, Agentic AI and other engineering features remain outside this redesign. No further task started.


## Phase 3D — Interactive 2D Digital Vehicle (2026-11-12)

**Status: Implemented and focused-tested in the existing Streamlit dashboard. Live-browser acceptance remains unverified.** This entry supersedes historical statements below that all impact UI/2D visualization remains unimplemented. Phase 1–3C domain behavior and migration safeguards were unchanged.

### Implementation and decisions

- Inspected only the dashboard/API, existing what-if and graph/twin interfaces, publication reader and relevant fixtures/tests. The starting working tree was clean. Reused Streamlit and its bundled custom-component bridge without adding dependencies or rebuilding the backend.
- Added the Interactive 2D Vehicle workspace. Approved baselines come from the existing integrity-checked `/jobs/{job_id}/approved` reader; other jobs use explicitly labelled staging records from the existing report. All API calls in this workspace are reads.
- Added a presentation adapter over actual twin membership, existing graph evidence and Phase 3C assessment reports. Component IDs, revisions, before/after variant applicability, electronic configuration, BOM relationships and explanatory paths come from records/engine output. No dependency traversal or compatibility rules were reimplemented in the UI.
- Added an SVG vehicle silhouette and labelled engineering zones, clickable record overlays and category badges based on explicit record metadata. Brakes, suspension, powertrain/battery, mechanical and electronic zones are illustrative. No missing physical component is fabricated. The custom iframe sends actual record IDs through Streamlit's component protocol; marker strings are HTML-escaped. Enter/Space and a native selector provide keyboard interaction.
- Added session-scoped import/selection of existing typed proposal JSON. Each selection runs the existing isolated engine against the current baseline, validates optional job context and rejects stale results. Original/proposed view switching and reset do not mutate engineering records. Added distinct unchanged/modified/potentially-affected/added/removed/unknown states, including retained markers for additions/removals in both views.
- Added selected-component details, revision comparison, affected-record table, findings, diagnostics, full provenance paths, unknown/truncated consequences and assessment download. Baseline engineering findings use the existing verifier. Assessments run in the Streamlit process; there is no new proposal endpoint, database collection, apply/publish action or automatic approval.
- Added `dashboard/__init__.py` to give scoped Mypy a consistent package identity; no broader packaging refactor. Corrected two line lengths and package resolution identified by initial static checks.

### Actual verification

Commands used `.\.venv\Scripts\python.exe`:

| Check | Command arguments after Python | Actual result |
|---|---|---|
| Focused vehicle/dashboard | `-m pytest tests/unit/test_vehicle.py tests/unit/test_dashboard.py -q --basetemp=.pytest_tmp/vehicle -p no:cacheprovider --tb=short` | **18 passed in 24.53 seconds** |
| Relevant regression, including final applicability/badge changes | `-m pytest tests/unit/test_vehicle.py tests/unit/test_dashboard.py tests/unit/test_what_if.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py -q --basetemp=.pytest_tmp/vehicle-regression -p no:cacheprovider --tb=short` | **158 passed in 17.66 seconds** |
| Ruff | `-m ruff check dashboard tests/unit/test_vehicle.py tests/unit/test_dashboard.py` | **Passed** |
| Scoped Mypy | `-m mypy dashboard/vehicle.py dashboard/vehicle_workspace.py` | **Success, two source files** |

- Nine new vehicle tests cover actual record/twin mapping, mechanical variant isolation, BOM provenance/electronic relationships, SVG selectable IDs and escaping, original/proposed switching, modified and potential-impact highlights, unknown references, add/remove markers, stale-result rejection, baseline immutability and the iframe selection protocol.
- Streamlit AppTest additionally loads a proposal, selects it, switches to proposed, selects a component, resets to original and handles a simulated SVG selection event. Added the ninth workspace to the existing dashboard/API TestClient checks, preserving the other eight cases.
- Existing what-if, mechanical, dependency, engineering/twin and migration regressions passed; mechanical tests retain four exact legacy fingerprints. No production engine or migration gate was changed.
- No complete unit suite, real MongoDB integration, live browser, benchmark or live LLM run was performed. No persistence was modified. Mocked-backend AppTest is not evidence of a live dashboard/MongoDB deployment or actual browser click dispatch.

### Exact files changed

- Created: `dashboard/__init__.py`, `dashboard/vehicle.py`, `dashboard/vehicle_workspace.py`, `dashboard/vehicle_component/index.html`, `tests/unit/test_vehicle.py`.
- Modified: `dashboard/app.py`, `tests/unit/test_dashboard.py`, `README.md`, `PROJECT_PROGRESS.md`.
- No dependencies, CI, API, persistence or engineering-domain modules changed. No commit or push performed.

### Limitations and next recommended work

- Native SVG markers are implemented, but browser rendering, pointer/keyboard event delivery and layout still need a live-browser acceptance check. Automated checks validate markup/protocol and simulate its Python-side event response; they do not execute iframe JavaScript in a real browser.
- Imported proposals are session-scoped, not durable/authenticated engineering records. No proposal editor, persistent list, approval or application workflow exists. Reset changes the view only; it does not discard or delete a proposal.
- Schematic zones and positions are illustrative. Explicit electronic functions/mechanical types determine badges; uncategorized records remain in the selectable overlay. No suspension/battery entity, geometry, mounting or physical compatibility is invented. Variant applicability means membership in constructed configurations, not engineering authorization.
- Small synthetic configurations are the verified scope. Large-fleet performance, filtering and dense-label usability remain unverified. Existing graph bounds and unassessed relationships remain visible through reports.
- Next recommended task: live-browser acceptance of selection, keyboard navigation and layout against representative mechanical/electronic records; then separately scope an authenticated persistent proposal lifecycle if approved. No 3D, LangGraph, Agentic AI or subsequent phase was started.


## Phase 3C — Isolated What-if Assessment (2026-11-12)

**Status: Implemented and focused-tested as an in-memory library. Broader Phase 3 remains in progress.** This checkpoint supersedes earlier statements that proposals are pending. On resume, `git status --short` was empty: Phase 3A/3B implementation was already present, but no Phase 3C module/tests or progress entry existed. No partial Phase 3C implementation was recreated.

### Implemented and architectural decisions

- Added `EngineeringProposal`, typed whole-record `RecordChange` operations and `Assessment` results in `app/what_if.py`. Captures proposal ID, creator, timezone-aware timestamp, optional job/product/variant context, baseline reference/digest and evidence. Supports add, replace and remove for existing domain entities; rejects duplicate operations, missing/existing identity conflicts, mismatched IDs, kind changes and invalid domain schemas.
- Canonical baseline digest uses existing Dataset serialization and SHA-256 digest utility, sorting records without changing meaningful list ordering. Duplicate baseline identities fail closed. Digest mismatch returns `stale` without executing changes or constructing a candidate.
- Deep-copy baseline records, revalidate proposal models, apply edits in deterministic ID order, and build original/proposed twins through existing builders. Compare all variants to retain shared-component exposure even when a narrower context is supplied. No existing fingerprint algorithm or serialization was modified.
- Reuse typed dependency graphs and reverse traversal for original and proposed configurations, preserving evidence for removed relationships, provenance, variant context, diagnostics, cycle handling and per-seed truncation flags. Direct change evidence includes before/after records; paths identify indirect assemblies, BOMs and variants.
- Run independent baseline/proposed engineering verification without source reconciliation. Intentional differences remain report evidence, never migration approval. Reports include both twin snapshots, differences, findings, diagnostics, date and explicit unassessed consequences. `assessed` describes execution, not validity or authorization.
- Pure discard returns a separate discarded result with candidate/report removed, retaining original proposal evidence. No database, migration service, source, staging or publication write is available. Existing migration gates remain unchanged.

### Actual verification

All commands used `.\.venv\Scripts\python.exe`:

- Initial Phase 3C checks: **12 passed in 0.32 seconds**. Added assignment/hardware coverage afterward.
- Combined relevant regression command: `-m pytest tests/unit/test_what_if.py tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py tests/unit/test_domain_mapping.py tests/unit/test_source_adapters.py tests/unit/test_mapping_workflow.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py -q --basetemp=.pytest_tmp/what-if-regression -p no:cacheprovider --tb=short`: **238 passed in 17.64 seconds**.
- After replacing the union TypeAdapter with the existing Dataset validator for Mypy compatibility, final focused command: `-m pytest tests/unit/test_what_if.py -q --basetemp=.pytest_tmp/what-if-final -p no:cacheprovider --tb=short`: **14 passed in 1.03 seconds**.
- Ruff: `-m ruff check app/what_if.py tests/unit/test_what_if.py`: passed after correcting fixture naming and import spacing.
- Scoped Mypy: `-m mypy app/what_if.py`: **Success, one source file**. Earlier adapter annotations failed static checking; using the existing Dataset boundary resolved this without suppressing errors.
- Baseline immutability assertions cover mechanical multi-edits, electronic version and variant assignment, including mutation of a returned candidate; baseline records remain equal to their original fixture. Combined regressions include four exact pre-Phase-3B fingerprints and existing migration/promotion safeguards.
- Tests also cover stale digest, discard, invalid operations/schema/duplicate baseline, add/remove and dangling diagnostics, provenance paths, variant isolation, deterministic reversed input, bounds and precise hardware differences.
- No complete unit-suite, real MongoDB, dashboard, benchmark or live LLM run was performed. Persistence/collections were not modified, so MongoDB integration was not required by this task. Historical MongoDB results below remain historical.

### Exact files and Git status

- Created: `app/what_if.py`, `tests/unit/test_what_if.py`.
- Modified: `README.md`, `PROJECT_PROGRESS.md`.
- Reused the existing mechanical fixture; no previous production code or tests were changed. No commit or push performed.

### Known limitations and next step

- In-memory only: no persistent lifecycle, API, UI, authenticated creator, apply/publish action or secure erasure. Frozen models contain mutable nested payloads; returned snapshots are detached copies, not tamper-proof stored evidence. Callers must supply the authoritative current baseline when assessing; the digest does not authenticate its origin.
- Whole-record edits only; one operation per ID, no rename/kind conversion or occurrence-level patch language. Schema-invalid requests fail rather than producing partial assessments. Structurally invalid but schema-valid candidates are reported with findings/diagnostics.
- Engineering checks retain existing synthetic rules and default `as_of=2025-06-01`; no physical fit, strength, safety or invented compatibility rules. Graph paths represent potential exposure, may truncate, and are not effectivity-filtered. Existing unsupported relationships remain unassessed.
- Next recommended approved task: define an authenticated, persistent proposal lifecycle and baseline retrieval contract before exposing assessments through API/UI. The 2D schematic and Agentic AI remain unimplemented; no further task is started.

## Latest verification update — 2026-11-08

The following results supersede older environment-blocker statements elsewhere in this document. Historical phase reports remain preserved as records of earlier verification.

### Confirmed results

- **Last complete unit-suite run:** 212 passed locally in 27.80 seconds at the Phase 2 checkpoint. This is historical evidence; the complete suite was not rerun for Phase 3A or 3B.
- **Phase 3B focused verification:** 39 new mechanical tests passed in 0.39 seconds; the final relevant regression run passed 224 tests in 6.21 seconds. Scoped Ruff and nine-module Mypy passed.
- **Phase 3A focused verification:** 87 passed in 1.01 seconds across graph, engineering/twin and migration tests, including 31 new graph cases. Scoped Ruff and two-module Mypy passed.
- **Latest MongoDB integration tests:** 6 passed locally in 4.16 seconds using real MongoDB and isolated test databases.
- **Focused migration tests:** 14 passed in 0.98 seconds; Ruff passed for `tests/unit/test_migration.py`.
- **Docker:** MongoDB service confirmed healthy through Docker Compose.
- **GitHub Actions:** Latest workflow reported successful after changing the CI runner from `ubuntu-24.04` to `ubuntu-22.04`.
- **Git:** Phase 3B changes are uncommitted; exact files are listed in its delivery section below. No commit or push was performed. Earlier clean-tree and delivery statements describe their historical checkpoints.

### Resolved blocker

The MongoDB 8.0 container previously failed to start in GitHub Actions because of a reported incompatibility with Linux kernels 6.19 and newer.

Changing the workflow runner to Ubuntu 22.04 resolved the observed CI failure in the latest run. This is an environment compatibility fix, not a modification to the application's engineering verification logic.

### Remaining verification work

- Live LLM provider calls have not yet been verified end-to-end.
- Phase 2 configuration-twin validation is complete. Broader simulation, remediation, dashboard and benchmark completeness reviews remain outside this phase; inspect existing coverage before any further development.
- Existing benchmark results remain historical evidence; no new benchmark execution is claimed.
- Production readiness, hardware validation, and vendor PLM integration are not claimed.

### Delivery policy

Continue development in small, explicitly approved tasks. Preserve completed functionality, use focused tests, and avoid unnecessary full-repository changes.

Documentation is part of the definition of done. After each meaningful checkpoint, synchronize README.md's public capabilities, architecture/workflow, safety behavior, technology purposes, setup and verified results with this tracker's detailed tasks, exact changed files, test evidence, bugs, limitations, remaining work, next step and Git status. Clearly distinguish implemented, tested, partial, planned and unverified work. Preserve historical information without presenting it as current verification; keep README.md capability-focused rather than adding a development diary. Review both documents at phase completion, and do not commit or push without explicit approval.

## Active delivery workflow

The user now requires phased delivery: finish and verify each phase, update README.md, then ask for explicit approval before starting the next phase. This supersedes the original autonomous phase progression. Existing code is retained as the baseline; approval checkpoints track subsequent review and development rather than claiming the code has not been built.

Current checkpoint: Phase 2 remains complete. Phase 3 Engineering Change Impact Intelligence includes completed/focused-tested Phase 3A Typed Engineering Dependency Graph and Phase 3B Mechanical Product Modelling. Proposals, impact workflows and UI/AI extensions remain pending separately approved tasks. Earlier build-phase numbering and verification counts remain historical.

## Phase 3B — Mechanical Product Modelling

**Status: Implemented and focused-tested (2026-11-08). Broader Phase 3 remains in progress.**

### Implementation and decisions

- Added typed `MechanicalPart` and `Assembly` records to the existing discriminated entity union and mapping/service/repository registries. Assemblies and subassemblies share one catalog type, with roles established by explicit BOM edges. Existing generated fixtures were not changed.
- Added `Bom.domain="mechanical"` and explicit `Variant.mechanical_bom_ids` applicability. Mechanical BOM roots/parents must resolve to assembly records; children may be mechanical parts, assemblies or existing ECU hardware. No applicability is inferred for unselected variants.
- Extended the Phase 3A builder rather than creating another graph engine. Mechanical nodes are explicit; legacy implicit assembly nodes remain BOM-scoped. Existing `configures` edges represent explicit variant/BOM selection with variant context; containment edges retain originating BOM, edge pointer, parent, child, quantity and revision. Mechanical change references retain the non-propagating `affects` annotation policy.
- Kept mechanical checks and product-structure extraction in `app/mechanical.py`. The common verifier dispatches mechanical checks alongside unchanged electronic compatibility checks. Detected missing/wrong-type roots/parents/children, catalog revision mismatch, duplicate edges/selections, empty/disconnected/cyclic structures, incorrect quantity roll-ups, lifecycle/effectivity errors and mechanical change approval/revision inconsistencies.
- Mechanical revisions are opaque, nonblank identifiers. Only equality with catalog/change expectations is evaluated; mechanical-only changes do not inherit the electronic alphabetic revision ordering convention. Shared component definitions under different parents are valid DAG relationships; weighted leaf quantities include every path. Duplicate same-parent/same-child edges remain invalid.
- Twins with explicit mechanical selections add version 1.1 `product_structure` containing selected BOMs, components/assemblies, relevant change records and graph provenance. Unresolved records remain unassessed placeholders; comparison uses precise component paths. Legacy snapshots remain version 1.0 with unchanged fingerprints. Empty new fields and the electronic domain default are omitted by serialization; four fingerprints captured before implementation are checked exactly.
- Mixed optional BOM/variant fields initially reached mapping review because the mapper attempted absent fields on legacy rows. The fix is constrained to missing canonical identity fields with declared optional defaults. Present values are retained; missing required fields, aliases and conversions still fail closed. Focused tests cover both default handling and retained checks.
- Registered `mechanical_parts` and `assemblies` with the existing publication reader/index mechanism and allowed the new kinds through the existing upload path. Pipeline version 1.4 prevents reuse of earlier verification results. No new API endpoint, what-if persistence, autonomous approval or promotion bypass was introduced.

### Actual verification

All commands used the existing `.venv` Python interpreter:

| Check | Command arguments after `python` | Result |
|---|---|---|
| New mechanical tests | `-m pytest tests/unit/test_mechanical.py -q --basetemp=.pytest_tmp/mechanical -p no:cacheprovider --tb=short` | **39 passed in 0.39 seconds** |
| Relevant regressions | `-m pytest tests/unit/test_mechanical.py tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py tests/unit/test_domain_mapping.py tests/unit/test_source_adapters.py tests/unit/test_mapping_workflow.py tests/unit/test_persistence_api.py tests/unit/test_traceability.py -q --basetemp=.pytest_tmp/mechanical-regressions -p no:cacheprovider --tb=short` | **224 passed in 6.21 seconds** |
| Scoped Ruff | `-m ruff check app/models.py app/mapping.py app/repository.py app/service.py app/impact_models.py app/mechanical.py app/dependencies.py app/verification.py app/twin.py tests/unit/test_mechanical.py` | Passed |
| Scoped Mypy | `-m mypy app/models.py app/mapping.py app/repository.py app/service.py app/impact_models.py app/mechanical.py app/dependencies.py app/verification.py app/twin.py` | Passed on **nine source modules** |

New tests cover model schemas, nonfinite/invalid mass and quantities, assembly/subassembly structure, reference/revision defects, cycles/duplicates, variant selection, shared-part roll-ups, graph provenance and reverse discovery, missing-node placeholders, deterministic mechanical snapshots, precise revision differences, mechanical change references, mixed-product source/restoration/promotion safeguards and four unchanged legacy fingerprints. The initial mixed-upload failure was diagnosed and fixed as described above; no test was disabled. Scoped formatting/type-annotation issues were corrected. Full-suite, real MongoDB integration, dashboard, benchmark and live LLM runs were not performed for this task; prior counts remain historical.

### Exact files changed

- Created: `app/mechanical.py`, `tests/unit/test_mechanical.py`.
- Modified: `app/models.py`, `app/mapping.py`, `app/impact_models.py`, `app/dependencies.py`, `app/verification.py`, `app/twin.py`, `app/repository.py`, `app/service.py`, `README.md`, `PROJECT_PROGRESS.md`.
- Registry changes in mapping/upload/publication are necessary to carry the new records through existing migration safeguards. Existing source adapters work through the extended Dataset model without modification. Existing tests/fixtures, API, UI, CI and dependencies were not changed. No commit or push was performed.

### Limits and remaining work

- This is declared product-structure integrity, not CAD/physics or a mechanical compatibility solver. There are no inferred geometry, fit, mounting, material, strength, load or safety rules. Optional mass is metadata only; mass roll-up is not implemented.
- Repeated component definitions across parents are supported; distinct occurrence identities and placement/effectivity ranges are not. The existing fixed verification as-of date remains 2025-06-01; graph traversal itself is not effectivity-filtered.
- Mechanical migration/promotion was tested with mongomock. Real MongoDB integration of the new collection kinds is unverified in this task. No user-facing mechanical UI or dedicated impact API exists.
- What-if proposals, automatic changes/approvals and Agentic AI are not implemented. Existing source-restoration review remains unchanged and must not be described as general engineering change authorization.
- Recommended next small task, subject to approval: design the isolated what-if assessment contract over the mixed mechanical/electronic graph, including baseline hashes, constrained edits and explicit rule/twin differences, before persistence or UI work. Do not start that work automatically.

## Phase 3A — Typed Engineering Dependency Graph

**Status: Implemented and tested (2026-11-08). The broader Phase 3 remains in progress.**

### Implemented contract and builder

- Added frozen Pydantic contracts for the six existing engineering entity kinds, BOM-scoped derived assembly nodes, typed relationships, provenance, resolution diagnostics and potential-impact paths. Unknown nodes preserve unresolved identities without pretending to resolve them.
- Added a pure NetworkX MultiDiGraph builder over existing normalized records. Parallel relationship types and variant-specific software bindings retain distinct deterministic edge keys.
- Provenance identifies the originating record/kind, normalized-record JSON pointer, and applicable variant, platform or BOM context. BOM edges retain parent/child, quantity and revision evidence. No source records are modified.
- Relationship types: `bom_root`, `contains`, `based_on`, `installs`, `runs`, `configures`, `requires`, `released_under`, `declares_compatible`, `applicable_to`, `allows_platform`, `communicates_with` and `affects`.
- Explicit references are distinguished from derived assembly nodes, configuration shortcuts and reverse representations of network pairs. Assembly identities are scoped to their BOM to avoid accidental merging across BOMs.
- Detected dangling/wrong-type references, duplicate record identities, repeated ambiguous bindings/BOM occurrences/network pairs, assembly/record identity collisions, unrooted BOM context and structural dependency cycles. Ambiguous identities never select an arbitrary duplicate record.
- Added deterministic reverse BFS with depth/result bounds, truncation reporting and a shortest explanatory edge path per node/variant context. Variant context prevents a software binding from propagating through another variant's installation of the same ECU. Cycles terminate through visited-state tracking.

### Architectural decisions and limitations

- Propagating edges use **dependent -> dependency** direction. Reverse traversal reports potentially exposed dependents, not proven failures, compatibility or approval. Every edge's engineering assessment remains `unassessed`; resolved means only that a reference has a supported, unambiguous target.
- Compatibility declarations, platform applicability/allowlists, communication and change annotations remain traceable but do not automatically propagate structural impact. The stored network pair is represented in both directions without inventing signal-flow behavior.
- Feature/function names are not first-class typed record references and are explicitly reported as unassessed. Unsupported entity schemas/fields are diagnosed rather than silently treated as supported records. Invalid/ambiguous links are retained but excluded from propagation.
- Graph serialization, insertion and traversal are deterministic for reordered input records. Provenance retains original list indices, so reordering relationship lists may legitimately change their evidence pointers. Topology is frozen after construction; this is not a persisted or signed graph snapshot.
- No variant-to-BOM applicability, physical compatibility or effectivity-filtered impact is inferred. The existing verifier remains authoritative for engineering rules; this graph does not replace it. No migration gate, twin implementation or fingerprint algorithm was modified.
- Mechanical parts, isolated what-if proposals, graph persistence, impact-report services, API/UI integration and agentic changes are **not implemented in Phase 3A**. No complete impact-intelligence workflow is claimed.

### Verification

| Command using the existing `.venv` Python | Actual result |
|---|---|
| `-m pytest tests/unit/test_dependencies.py -q --basetemp=.pytest_tmp/graph -p no:cacheprovider --tb=short` | Initial graph implementation: 28 passed in 0.22 seconds |
| `-m pytest tests/unit/test_dependencies.py tests/unit/test_engineering.py tests/unit/test_migration.py -q --basetemp=.pytest_tmp/graph-regression -p no:cacheprovider --tb=short` | Final combined run: **87 passed in 1.01 seconds**, including all 31 graph cases |
| `-m ruff check app/impact_models.py app/dependencies.py tests/unit/test_dependencies.py` | Passed |
| `-m mypy app/impact_models.py app/dependencies.py` | Passed on two modules |

Focused coverage includes entity/edge types, parallel relationships, provenance, explicit/derived distinctions, dangling and ambiguous references, software/BOM cycles, deterministic paths, variant-context isolation, traversal bounds, unassessed semantics, BOM scoping and unchanged twin fingerprints/source inputs. Existing engineering/twin and migration tests passed in the same run. Initial formatting/type-annotation findings in the new modules were corrected; no functional test failure was suppressed. The full unit suite, MongoDB integration, benchmarks, UI and live LLM checks were not rerun for this pure internal graph task.

### Exact files and next task

- Created: `app/impact_models.py`, `app/dependencies.py`, `tests/unit/test_dependencies.py`.
- Modified: `PROJECT_PROGRESS.md` only among existing files. Existing models, fixtures, verification, service, twin, persistence, API, dashboard, dependencies and CI remain unchanged.
- README.md is unchanged because no new application-facing workflow has been completed. Its earlier suggested simulation direction is superseded by the approved Phase 3 direction recorded here; public impact capability documentation should accompany an integrated capability.
- Recommended next small task, subject to approval: review/design explicit mechanical-part and variant-to-BOM applicability contracts against this graph, without yet implementing proposals or UI. Mechanical extensions and all other Phase 3 steps remain pending.
- No commit, push or subsequent task was started.

## Plan
1. Define versioned domain models and seeded legacy datasets with isolated truth labels.
2. Implement profiling, constrained mappings, and bounded LangGraph review workflow.
3. Implement immutable source capture, MongoDB staging, reconciliation and gated promotion.
4. Implement independent engineering rules and source/target configuration twins.
5. Implement fictional speed/braking state machines and repeatable fault scenarios.
6. Add auditable repair proposals with explicit approval and revalidation.
7. Add FastAPI, Streamlit workspaces, exports and benchmark experiments.
8. Run unit and available integration checks; record actual results and limitations.

## Actual verification (2026-11-07)

- Python 3.13. Latest Phase 3 regression: **171 passed, 1 skipped**. The skipped check requires explicitly opted-in real MongoDB.
- Ruff: passed. Mypy: passed for models, mapping, constrained resolution and independent source adapter modules.
- Streamlit AppTest exercised all eight pages against FastAPI with a mongomock test database, including dataset generation, staged migration and simulation buttons.
- Benchmark executed: two schemas, two fleets/schema, three modes, 66 case evaluations. Mapping accuracy and pre-injection record correctness 100% in offline mode. Complete verification detected all ten injected fault types per schema. Schema-only modes detected zero deliberately schema-valid faults.
- Intrinsic rules detected 8/10, rules plus independent reconciliation 10/10, configuration twin comparison 9/10, behavior 5/10. Incremental twin detections beyond full rules: 0/10. No LLM benefit is claimed.
- Seven scenario traces and an additional runtime sensor-outage trace are saved under `benchmarks/scenarios/`.
- `benchmarks/test-results.xml`, `benchmarks/check-results.json`, `benchmarks/results.json` and `requirements-lock.txt` preserve reproducible evidence.
- Docker client exists, but the daemon pipe is unavailable. No local `mongod` executable was found. Real MongoDB integration was not run.
- Live structured LLM calls were not run; provider boundaries were tested with deterministic fake providers and exceptions. CI is defined but remote execution has not occurred.

## Historical feature acceptance matrix (2026-11-07)

"Implemented and tested" means the listed local/unit checks passed; it does not imply production or hardware validation. Integration-dependent rows explicitly retain their remaining qualification.

| Feature | Status | Evidence / remaining scope |
|---|---|---|
| Versioned domain schemas | Implemented and tested | All six entity types, dates, semantic software versions, invalid quantities/versions |
| Seeded synthetic datasets and ground truth | Implemented and tested | Sources A/B, B/C revisions, two releases, multi-level BOMs, isolated fault labels |
| Profiling and baseline schema mapping | Implemented and tested | Both sources round-trip exactly, gram conversion, enum registry, ambiguity checks |
| LangGraph workflow and bounded repair | Implemented and tested | Offline graph, fake provider failures, retry cap, history, human review |
| Live LLM mapping provider | Implemented but not integration-tested | Structured output and configurable model/endpoint; no live model call |
| Deterministic transformation registry | Implemented and tested | Allowlist, required targets, types, unknown operations and evidence requirements |
| PyMongo repositories and indexes | Implemented but not integration-tested | mongomock coverage; real service unavailable |
| Idempotent jobs, provenance and staging | Implemented and tested | Test-double round trips, unique sources, source preservation, digest gates |
| Real MongoDB migration and promotion | Blocked | Start Docker Desktop/local MongoDB and set AUTOPLM_TEST_MONGODB_URI |
| Engineering compatibility verifier | Implemented and tested | Hardware/software revision, lifecycle, interfaces, dependencies, platform support, unknown critical states |
| BOM graph verification | Implemented and tested | Cycles, missing parts, invalid edges, quantities, revision, roll-up, duplicates |
| Variant / feature / network rules | Implemented and tested | Presence, platform restrictions, dependencies, disconnected topology |
| Engineering changes and reconciliation | Implemented and tested | Approval, progression, effectivity, supersession, values, units, identities |
| Configuration twins and comparison | Implemented and tested | Source/target equality and semantic defects; duplicates handled by separate rule |
| SimPy behavioral state machines | Implemented and tested | Seven scenarios, repeatable traces, runtime sensor loss; no vehicle physics validation |
| Repair planning and human gates | Implemented and tested | Offline/fake agent actions, before/after checks, approval, rejection, stale proposals, immutable approved jobs |
| Live LLM remediation | Implemented but not integration-tested | Source-field action planner with independent candidate validation |
| FastAPI routes and report exports | Implemented and tested | TestClient with mock MongoDB; JSON/CSV/escaped HTML, job/review/simulation routes |
| Streamlit / Plotly dashboard | Implemented and tested | All eight pages in AppTest with mocked-database backend; live MongoDB path remains unverified |
| Fault injection and benchmark scoring | Implemented and tested | Ten faults, isolated labels, paired modes, confusion matrices, attribution, actual runtime |
| Automated tests / scoped typing / lint | Implemented and tested | Local commands and machine-readable reports |
| Docker Compose and CI configuration | Implemented but not integration-tested | MongoDB service and isolated real integration job defined; daemon/remote runner not exercised |
| Documentation / examples / environment template | Implemented and tested | CLI examples and synthetic evidence generated locally; real service commands await daemon |

## Decisions and limitations

The source adapter and verifier remain independent of the proposed agent mapping. Approval uses a single-document publication manifest suitable for standalone MongoDB. Materialized entity records are job-scoped snapshots. No transaction support or global part catalog is claimed.

Repairs restore source facts; invalid source engineering remains rejected. New engineering values require a separately approved source/change revision. In-process jobs require explicit interrupted-worker recovery. Application-level audit append-only behavior does not prevent database administrators from editing records. Reviewer names are not authenticated identities.

No SQLite, paid infrastructure requirement, public deployment, GitHub push, vendor connector, production readiness or real hardware validation was introduced. Remaining integration blockers are the real MongoDB service and live LLM execution. The supported synthetic portfolio scope is implemented; production vendor adapters, authentication, distributed execution and physics validation are future work, not implemented features.

## Follow-up verification improvements

- Replaced source normalization's reuse of the baseline mapper/transform function with independently implemented source adapters. The earlier implementation shared execution code despite the intended independent boundary. Handwritten fixtures cover both contracts; intentionally breaking the migration mass conversion now causes rejection for both schemas.
- Added critical source-row provenance validation. Swapped complete records and changed source annotations are detected even when record-set comparison and twin equality cannot detect them. Promotion checks current annotations, and approved restoration repairs restore them.
- Reject infinite and NaN masses/BOM quantities at the domain boundary and nonfinite source masses in the adapter.
- Bumped pipeline version to 1.1 so jobs do not reuse earlier verification results.
- Rechecked Docker outside the sandbox: the Docker Desktop Linux engine pipe remains absent. Real MongoDB integration remains blocked by the stopped daemon, independently of sandbox configuration access.
## Phase 2 — Digital Twin Validation

**Status: Completed (2026-11-08). Implementation and local verification are complete, as confirmed by the user. Publication requires separate approval.**

This section follows the current Digital Twin Validation task name; the older synthetic-data Phase 2 delivery below remains a separate historical checkpoint.

### Completed
- Constructed source and target configuration twins containing platform/variant data, ECU hardware/software, topology, related BOM/change data and initial states.
- Identified an ECU-ordering sensitivity in digital twin fingerprint generation.
- Added a regression test for semantically equivalent ECU configurations.
- Canonicalized installed ECU ordering without modifying source records.
- Confirmed that equivalent ECU configurations generate identical fingerprints.
- Matched ECU nodes by identifier for recursive comparison; ignored the derived fingerprint when reporting configuration differences.
- Verified precise hardware revision difference reporting at `/nodes/<ECU_ID>/hardware/hardware_revision`. Corrected misplaced ordering assertions in the engineering tests; the focused engineering run passed 38 tests in 0.14 seconds at that checkpoint.
- Existing regressions also verify precise software version differences, added/removed ECU node evidence and fail-closed handling of missing software configuration. Their test names are recorded below; no additional focused test count is inferred from the earlier 38-test checkpoint.
- Confirmed duplicate engineering identities are reported before ID-based lookups collapse records. Earlier focused regression checks covered both duplicate orderings, migration rejection and fresh promotion validation; no production safety-gate fix was needed.
- Added three migration-safety regression tests using the existing generated datasets and service fixture:
  - `test_incompatible_software_blocks_approval_even_when_source_and_target_twins_match`: revision-incompatible brake software produces `HW_SW_REVISION` findings and rejection even with equal source/target twins.
  - `test_genuine_twin_difference_independently_blocks_promotion`: compatible target-only version drift produces actual `/nodes/<ECU_ID>/software/version` differences and fails validation. A test-scoped override omits reference reconciliation while retaining real engineering rules and real twin construction/comparison, proving twin differences independently block promotion.
  - `test_compatible_software_version_change_with_updated_source_expectation_is_approved`: a compatible release supplied in the source before ingestion passes engineering checks, exact source/target comparison and promotion. Captured source records are not modified.
- Added `assert_fresh_validation_blocks_cached_approval`, used by both rejection tests: even a forged cached `verified` status, cached passing result and matching staging digest cannot bypass fresh validation. No software records are published.
- Preserved all production validation/promotion gates and public interfaces; this migration-safety task required test changes only.

### Regression coverage

In addition to the three migration-safety tests named above, the completed phase includes these existing checks in `tests/unit/test_engineering.py`:

- `test_twin_equality_and_semantics`: identical configurations compare equal and changed software content is detected.
- `test_twin_equivalent_when_installed_ecu_order_changes`: equivalent ECU ordering preserves fingerprint and comparison equality.
- `test_twin_reports_precise_hardware_revision_difference` and `test_twin_reports_precise_software_version_difference`: exact ECU-level paths and before/after values.
- `test_twin_reports_removed_ecu` and `test_twin_reports_added_ecu`: whole-node differences with the absent side represented by `None`.
- `test_missing_software_configuration_is_rejected`: missing installed software produces `COMPATIBILITY_UNKNOWN`.
- `test_duplicate_identity_is_reported_even_when_lookup_shadows_a_record`: duplicate findings survive both conflicting-record orderings.

Existing migration checks for tampered staging, duplicate engineering identities, approval/manifests and source preservation remain in place. The latest complete unit run below includes these tests; no separate new run is claimed here.

### Latest verification

Commands used the existing `.venv` Python interpreter:

| Check | Command arguments after `python` | Actual result |
|---|---|---|
| Focused migration tests | `-m pytest tests/unit/test_migration.py -q --basetemp=.pytest_tmp -p no:cacheprovider --tb=short` | 14 passed in 0.98 seconds |
| Complete unit suite | `-m pytest tests/unit -q --basetemp=.pytest_tmp/unit -p no:cacheprovider --tb=short` | 212 passed in 27.80 seconds |
| Real MongoDB integration | `-m pytest tests/integration -q --basetemp=.pytest_tmp/integration -p no:cacheprovider --tb=short` | 6 passed in 4.16 seconds; `AUTOPLM_TEST_MONGODB_URI=mongodb://127.0.0.1:27017` |
| Focused Ruff | `-m ruff check tests/unit/test_migration.py` | Passed |

The initial sandboxed unit run had 210 passes and two CLI-fixture setup errors from Windows temporary-directory permissions. The same suite was rerun outside the sandbox and all 212 tests passed. No failing test was removed or disabled. Mypy, benchmarks and GitHub Actions were not rerun for this task; their earlier results are historical. This documentation update did not rerun tests or rewrite saved test reports.

### Exact files changed

- Migration-safety implementation task: **only `tests/unit/test_migration.py`** (three tests and one shared assertion helper).
- Initial documentation follow-up: only `PROJECT_PROGRESS.md`. The subsequent documentation-maintenance checkpoint updates **`README.md` and `PROJECT_PROGRESS.md`** to synchronize the public safety guarantees, verified results and internal status under the user's new maintenance rules.
- Earlier twin/order work involved `app/twin.py` and `tests/unit/test_engineering.py`; neither was modified in the migration-safety task or either documentation follow-up.
- No tests were rerun or reports regenerated for documentation maintenance. CI, dependencies and production code were not changed in this delivery. No commit or push was performed. The next recommended task and outstanding limitations below remain unchanged.
- README status refresh: preserved its existing sections and historical checkpoints, added a public summary of verified Phase 1 foundation capabilities and completed Phase 2 validation behavior, explicitly marked remaining Phase 2 work in progress, and corrected historical database-unverified wording. This refresh changes only `README.md` and `PROJECT_PROGRESS.md`; results remain the previously executed 14 migration, 212 unit and 6 integration passes.
- Phase 2 closure documentation: **only `README.md` and `PROJECT_PROGRESS.md`** changed in this request. README now has a dedicated Digital Twin Validation section, completed status, ECU presence/difference semantics and an explicit fresh-promotion gate in the architecture. Production code, tests and saved reports were untouched. The migration regression implementation belongs to the preceding task; its test file is unchanged in the current working tree. No commit or push was performed.

### Engineering decisions

- Canonicalize installed-ECU ordering, not every list or every graph-equivalent representation. Fingerprints summarize snapshots; comparison examines actual content instead of treating the hash itself as engineering evidence.
- Report added/removed nodes at the ECU identifier path, with the absent side `None`. Presence detection does not approve the added ECU's engineering compatibility.
- Keep engineering findings and twin differences independent: either prevents validation success. Duplicate safety remains enforced by the deterministic verifier before lookups collapse identities.
- Preserve exact source expectations. The compatible-release regression updates the expected source before ingestion; it does not mutate captured provenance or introduce an approval policy for target drift.
- Preserve digest checks, human authorization, fresh promotion validation and publication manifests. The twin-only regression isolates reference reconciliation in the test only; production gates remain unchanged.

### Next phase and remaining work

- **Recommended next phase: Phase 3 — Deterministic Behavioral Simulation Validation** under the current delivery numbering. This is a proposed next scope, distinct from the older schema-mapping Phase 3 checkpoint below; it has not started.
- First small task, subject to approval: inspect the existing SimPy model and scenario tests, identify actual gaps, and propose focused coverage without recreating completed simulation work.
- Candidate follow-up tasks: verify modeled ECU initialization/state transitions, deterministic event ordering and repeatable traces; inspect interface-failure and runtime sensor-outage coverage; document signal/timing assumptions and confirm simulation cannot bypass engineering approval. Implement only approved gaps.
- A migration-level missing-required-ECU regression remains optional future hardening after checking existing coverage, not an outstanding prerequisite for the completed Phase 2.
- No new phase, commit or push is authorized by this documentation update. Broader simulation acceptance, live integrations and production readiness remain outside this phase's completion claim.

### Known limitations and unverified functionality

- Migration currently requires exact source preservation. A compatible target-only software version change is still rejected; there is no implemented policy allowing selected source/target deltas. The positive regression changes the expected source before ingestion rather than weakening comparison.
- Service regression tests use mongomock. The six real MongoDB integration tests passed separately; they do not establish that every new service regression was exercised against real MongoDB.
- The twin-only isolation test overrides only the verifier's reference-reconciliation boundary. It is not evidence of a deployed configurable comparison policy.
- Live LLM calls, production PLM connectors and real automotive hardware behavior remain unverified. The twin and its behavioral model use synthetic engineering assumptions.

### Engineering impact
Avoids false-positive twin differences caused solely by installed-ECU ordering, reports genuine configuration changes precisely, and verifies that engineering findings or twin differences block migration approval despite stale cached approval data. Compatible releases remain acceptable when engineering constraints and the authoritative source expectation agree.

## Phase 2 delivery

Completed within the user's approved phase scope. Corrupted legacy exports now retain original source identifiers across deletion faults and allocate new identifiers only for injected duplicate rows. Corruption uses independently normalized clean inputs; duplicate identities/source IDs and non-synthetic inputs fail explicitly. Synthetic fault labels remain separate from agent inputs.

Added 32 tests covering both schemas, seeded random-state isolation, 1/3/1,000-fleet sizes, size limits, clean engineering consistency, revision/release/interface diversity, all ten faults per schema, source preservation and CLI exports in temporary directories. Refreshed schema A/B examples (39 records each), the matching corrupted revision example, canonical truth and labels. Added data/synthetic/README.md and updated the evidence-building script to retain the same three-fleet corruption source on regeneration.

Focused result: 32 passed. Full regression: 123 passed, 1 real-MongoDB test skipped. Ruff passed; Mypy passed on four scoped modules. Approval for Phase 3 is pending.

## Phase 3 delivery

Phase 3 was explicitly approved. Profiles now expose unit suffixes and relationship targets with detached samples. Mapping validation rejects unmapped fields, duplicate source assignments, unsupported unit operations, missing/inapplicable enum dictionaries and unsafe string coercion. All rows are validated, including values beyond the sampled examples.

Malformed structured responses now consume bounded attempts and escalate to review instead of escaping proposal validation or accepting an empty plan. Integer retry limits are restricted to 1–5. Detached provider inputs protect historical errors and source values; transformed nested values are copied. Provider exception messages remain redacted to exception class. Live prompts include a constrained transformation contract.

Added 48 focused tests, including both schemas across six entity types, failed-then-successful repairs, malformed output, timeout exhaustion, confidence/assumption gates, source/state isolation and a fake live-provider constructor/prompt boundary. Full regression: 171 passed, one real-MongoDB test skipped. Ruff and four-module scoped Mypy passed; app/agents.py additionally passed Mypy. No live LLM calls were made.

Pipeline version 1.2 separates cached jobs from the earlier mapping contract. README.md and docs/MAPPING.md record the implementation, evidence and limits. Approval for Phase 4 is pending.

The user explicitly authorized committing and pushing Phase 3 before any next phase. This delivery includes mapping/agent changes, 48 focused tests, documentation and local verification evidence. Phase 4 remains paused pending separate approval. The earlier workflow-only CI fix was already committed and pushed as bfdc93c.

## Phase 2 GitHub Actions failure investigation

The user reported the failed push for commit f068e31. Public GitHub API metadata identifies run 42374959108/job 128410552472: dependency installation, Ruff and Mypy passed; pytest failed, and benchmark/artifact steps were skipped. The full log endpoint returned HTTP 403 without repository-admin authentication; failure annotations contain only exit code 1. The exact failing traceback has been requested.

Exported the exact committed Phase 2 tree into an isolated ignored artifacts directory, preserving all uncommitted Phase 3 work. On installed Windows dependencies, its lint and type checks passed and pytest reported 123 passed, 1 real-MongoDB test skipped. This does not reproduce Linux CI or its enabled real database integration. Local diagnostic details are in artifacts/phase2-ci-diagnosis.json.

Improved CI with named steps, a MongoDB health check, a job timeout, resolved dependency output, pytest JUnit output and unconditional evidence upload. YAML parsing passed locally. No failing tests were disabled. No commit or push was performed, and Phase 4 approval remains pending.

The user subsequently supplied the traceback: 123 passed, 1 failed. The real MongoDB integration test failed on its initial ping with connection refused at localhost:27017; no migration assertions ran. The exact container readiness/lifetime/port cause is not established by that traceback. CI now uses the service's assigned host port at 127.0.0.1, adds a bounded runner-side ping before tests, and captures Docker inspect/log output on failure. A successful GitHub rerun remains unconfirmed.

### Dashboard entry-point rename
- Renamed dashboard/app.py to dashboard/streamlit_app.py
  to avoid collision with the root app Python package.
- Updated active test, architecture, file inventory and launch references.
- No engineering logic changed.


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

Paths inspected: app/oidc_auth.py, tests/unit/test_oidc_auth.py and the installed PyJWT timestamp
validators. exp expiry remains handled by PyJWT; iat/nbf future errors are distinct internally fixed
exceptions. Non-convertible timestamp values are classified by PyJWT, while numeric strings/floats/
booleans that pass coercion still fail the existing strict integer checks. Lifetime zero/negative/over3600
still rejects. No clock-skew or token-duration cause has been established for the actual hosted token.

Files in this targeted change: app/oidc_auth.py; tests/unit/test_oidc_auth.py; README.md;
PROJECT_PROGRESS.md; all five docs/learning/*.md. Existing uncommitted documentation/UI/3D work is
preserved and excluded from staging through HEAD-plus-this-entry documentation versions.

Commands using existing .venv/Scripts/python.exe:
```powershell
python -m pytest tests/unit/test_oidc_auth.py tests/unit/test_reviewer_login.py tests/unit/test_azp_diagnostic.py tests/unit/test_review_identity.py tests/unit/test_reviewer_provisioning.py tests/unit/test_investigation_review.py tests/unit/test_investigation_workspace.py tests/unit/test_promotion_authorization.py -q --tb=short --basetemp=artifacts/phase6-precise-timestamps -p no:cacheprovider
python -m ruff check app/oidc_auth.py tests/unit/test_oidc_auth.py
python -m mypy --explicit-package-bases app/oidc_auth.py app/review_auth.py
git diff --check
```

Owner authorizes this targeted commit/push with message `fix: identify precise OIDC timestamp rejection reasons`.
Commit/push outcome is reported separately after execution. No Auth0/secrets/permissions changes or
deployment command are part of this checkpoint. render.yaml has autoDeployTrigger off; actual hosted
control-plane behavior has not been verified. Next: separately approve/perform Render deployment and
observe the precise reason code; no Phase7 or successful Phase6 closure is claimed.
