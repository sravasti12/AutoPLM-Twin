# Technical decisions and trade-offs

Baseline: c191032, 2026-11-29. These records distinguish **observed implementation choices** from
**proposals awaiting approval**. For older choices, alternatives and rationale below are retrospective
engineering analysis of the source—not a claim that a historical design meeting considered every option.
Add dated updates/superseding records rather than silently replacing earlier decisions.

## TD-01 — Preserve source, stage transformations, gate publication

**Status:** observed implementation; app/service.py and app/repository.py; tests/unit/test_migration.py.

- **Problem:** individually valid converted records can be incomplete, inconsistent or changed after review.
- **Options for comparison:** write directly to approved collections; wrap everything in a transaction;
  or stage work and publish through an independently checked manifest.
- **Selected approach:** retain source, validate staging and commit an approved job manifest only after
  fresh validation, digest/count checks, conditional state lock and authenticated explicit promotion.
- **Why it fits:** preserves evidence and blocks use of partial publication without requiring every operation
  to be one multi-document transaction.
- **Trade-offs / rejected alternatives:** direct writes lose a meaningful review boundary; whole-workflow
  transactions would not by themselves verify engineering meaning and can complicate long/provider work.
- **Future consequences:** every approved reader must honor manifest integrity; audit authorization can
  precede a crash without a completed publication. Recovery must not rewrite historical events.

## TD-02 — Independent source reconciliation, not mapper self-confirmation

**Status:** observed implementation; app/source_adapters.py, app/mapping.py; test_source_adapters.py.

- **Problem:** using a mapper's own transformations as its only oracle could confirm the same mistake twice.
- **Options:** trust model output, reuse the exact mapper for expected values, or independently implement
  supported source contracts.
- **Selected approach:** source_adapters.normalize_source supplies a separate expected interpretation for A/B.
- **Why it fits:** bugs in proposed unit/field mapping can be detected by a differently implemented path.
- **Trade-offs / rejected alternatives:** more code and adapter maintenance; independence is scoped because
  canonical schemas/defaults are shared. Blind model trust and circular self-validation provide weaker evidence.
- **Future consequences:** a new legacy source requires a reviewed adapter, not a claim of automatic generality.

## TD-03 — Typed MultiDiGraph with provenance and variant context

**Status:** observed implementation; app/impact_models.py, app/dependencies.py; test_dependencies.py.

- **Problem:** an assembly-child edge, software dependency and declared compatibility have different meanings.
- **Options:** flat reference lists, a simple graph, or a directed multigraph with typed evidence.
- **Selected approach:** dependent -> dependency MultiDiGraph edges with origin, context and provenance;
  deterministic bounded reverse traversal reports potential exposure and unresolved issues.
- **Why it fits:** multiple relationships survive between the same entities and paths remain explainable.
- **Trade-offs / rejected alternatives:** context-aware traversal is more involved than following every edge;
  a plain undirected graph would lose direction and incorrectly merge meaning/variant exposure.
- **Future consequences:** adding a relationship needs an explicit propagation policy. Connectivity never
  certifies compatibility or permits silently guessing missing references.

## TD-04 — In-memory, digest-bound what-if copies

**Status:** observed implementation; app/what_if.py; test_what_if.py and test_vehicle.py.

- **Problem:** users need to inspect hypothetical changes without corrupting the approved baseline.
- **Options:** mutate records and roll back, create persistent branches, or assess a typed copied candidate.
- **Selected approach:** whole-record add/replace/remove operations, baseline digest check, deep copies and
  existing verification/twin/graph functions; discard returns a separate discarded assessment.
- **Why it fits:** gives a small, deterministic assessment boundary without inventing a publication lifecycle.
- **Trade-offs / rejected alternatives:** session proposals do not survive as durable change-management
  branches. Mutate-and-revert risks leakage on failure; full persistent branching exceeds implemented scope.
- **Future consequences:** persistence/apply/approval would require a separate reviewed design, not just a button.

## TD-05 — Structured AI proposals bounded by deterministic evidence

**Status:** observed implementation, live behavior unverified; app/agents.py, investigation.py, resolution.py.

- **Problem:** an LLM can misunderstand schema semantics, repeat useless tools or invent engineering claims.
- **Options:** free-form autonomous execution, deterministic-only workflows, or typed bounded AI assistance.
- **Selected approach:** LangGraph state transitions, validated schemas, deterministic tools/transforms,
  bounded attempts and citation validation; offline providers remain available.
- **Why it fits:** orchestration is explicit and generated suggestions cannot authorize publication.
- **Trade-offs / rejected alternatives:** provider variability/latency remain, and valid JSON alone does not
  prove truth. Unrestricted tool/code execution is rejected; deterministic-only operation remains useful but
  does not verify live LLM functionality.
- **Future consequences:** new tools/providers need grounding/failure tests and actual live acceptance;
  never improve evaluation scores by relabeling missing reasoning as grounded.

## TD-06 — Independent JWT checks plus revocable reviewer grants

**Status:** observed implementation; app/oidc_auth.py, review_auth.py, security_store.py; OIDC/security tests.

- **Problem:** a UI-supplied name or token profile/email role is not trustworthy engineering authorization.
- **Options:** trust Streamlit identity, use hosted static bearer secrets, or verify API tokens and current grants.
- **Selected approach:** Auth0 access token independently verified by FastAPI; issuer/subject grant checked
  in MongoDB; authenticated principal subject supplies decision identity. Local static registry is separate.
- **Why it fits:** new accounts have no engineering permission, and grant revocation need not wait for expiry.
- **Trade-offs / rejected alternatives:** authorization depends on secure database/provider availability and
  fails closed when unavailable. UI-only roles and production static registry fallback are rejected.
- **Future consequences:** real provider/claims/callback and account lifecycle require hosted acceptance;
  token expiry, provider logout and grant revocation remain separate mechanisms.

## TD-07 — Durable quotas and non-expiring execution locks

**Status:** observed implementation; app/security_store.py and execution_security.py; test_oidc_auth.py.

- **Problem:** process-local limits vanish on restart and cannot reliably coordinate concurrent workers.
- **Options:** local counters, expiring leases, or shared atomic quota/lock documents.
- **Selected approach:** MongoDB quotas, conditional lock acquisition and exact-owner operator recovery;
  quota TTL cleans old counters, not still-running work.
- **Why it fits:** shared enforcement persists across process instances and does not silently release a lock
  merely because slow work exceeds a timer.
- **Trade-offs / rejected alternatives:** crashed workers can strand capacity. Automatic expiry without a
  sound lease protocol could permit overlapping operations; broad database privileges are unnecessary.
- **Future consequences:** operators need recovery procedures and monitoring; database updates are not
  cryptographic tamper-proof auditing or automatically safe field-level permissions.

## TD-08 — Public snapshots separated from private engineering records

**Status:** observed implementation; app/public_samples.py and dashboard/public_workspace.py.

- **Problem:** a portfolio visitor should browse examples without gaining private reads or execution rights.
- **Options:** anonymous database-backed reports, a shared service token, or packaged allowlisted samples.
- **Selected approach:** fixed synthetic catalog, typed projections and hashes; no private DB fallback.
- **Why it fits:** public browsing does not require credentials, Atlas or unrestricted live LLM calls.
- **Trade-offs / rejected alternatives:** existing projections are deliberately too narrow for complete new
  visual scenes. A public full-record query or shared privileged token would break the isolation boundary.
- **Future consequences:** new scene fixtures must be explicitly synthetic/reviewed, bounded and separately
  versioned; preserve existing hashes/contracts instead of silently broadening them.

## TD-09 — Three.js versus Plotly for the proposed vehicle

**Status:** Phase 0 recommendation, **not yet implemented or approved as Phase 1 work**.

- **Problem:** the mission requires a recognizable selectable 3D vehicle, mesh picking, camera presets,
  body transparency, exploded assemblies and later event playback—not a generic scatter plot.
- **Options compared:** extend SVG only; Plotly 3D charts; Three.js inside the existing Streamlit component;
  replace the frontend with React or another application.
- **Recommended approach:** a pinned, locally packaged Three.js renderer with OrbitControls and Raycaster,
  original procedural non-OEM geometry and a Python-computed scene contract. Preserve SVG fallback.
- **Why proposed:** gives direct control of meshes, materials, scene hierarchy and animation while reusing
  the current Python/component boundary. Plotly remains useful for existing charts; it is less suited to the
  requested vehicle scene graph and fine-grained mesh interaction.
- **Trade-offs / alternatives rejected for this requirement:** more JavaScript/WebGL, asset provenance,
  lifecycle and real browser testing than a chart. SVG-only cannot meet mandatory 3D. A frontend rewrite or
  extra hosting service is unnecessary absent a demonstrated blocker.
- **Future consequences:** pin complete matching vendor imports/licenses, package assets, validate all IDs,
  dispose GPU resources, cap render work and test mobile/installed/hosted WebGL. Do not move engineering
  compatibility logic into JavaScript. Revisit this recommendation if approved Phase 1 demonstrates a blocker.

## TD-10 — A permanent learning system alongside delivery docs

**Status:** implemented documentation workflow by explicit user request, 2026-11-29.

- **Problem:** generated working code is not equivalent to independently understood engineering knowledge.
- **Options:** explain only in chat, maintain a final handover only, or keep a source-grounded phase journal.
- **Selected approach:** five learning documents, repository AGENTS.md guidance, append-only entries,
  diagrams, status-tagged decisions and ten-part phase learning summaries with exercises.
- **Why selected:** builds a traceable study path while the relevant design/debugging context is still available.
- **Trade-offs / rejected alternatives:** adds maintenance work; a stale manual can be misleading. Chat-only
  explanations are harder to revisit, and an end-only handover loses intermediate failures/trade-offs.
- **Future consequences:** documentation is part of phase completion. Do not check off exercises for the
  owner or claim independent authorship/learning. Final handover must use actual then-current evidence.

## New decision template

Use a new ID and date. State implemented/proposed/superseded status and source/test evidence. Record
problem, options, selected/recommended approach, rationale, trade-offs/rejected alternatives and future
consequences. Distinguish an actual historical choice from a retrospective comparison. Link any correction
or superseding decision to the earlier record and explain why the design changed.


## TD-11 — Implement the Phase 1 Three.js adapter, superseding TD-09's proposal

**Status:** approved and implemented locally, 2026-11-29; hosted deployment unverified.

- **Problem:** actual browser vehicle interactions are needed while existing domain/security architecture stays intact.
- **Options:** SVG-only extension; chart-based Plotly vehicle; separate React application; Three.js in the existing iframe.
- **Selected:** Three.js 0.181.2 plus matching OrbitControls, vendored with MIT license/hashes; procedural original generic car; existing Streamlit v1 bridge supports both scene JSON and legacy SVG.
- **Why:** supports mesh picking, continuous camera controls and exploded offsets without a framework rewrite, runtime CDN, backend rewrite or OEM licensing ambiguity.
- **Trade-offs:** custom JavaScript/GPU lifecycle, packaging and browser checks are required. The small procedural model is illustrative, not CAD. Matching transitive vendor files must be reviewed together.
- **Rejected:** Plotly remains useful for graphs but would require awkward workarounds for this mesh interaction model; SVG remains fallback, not a substitute for 3D. A separate frontend would add unnecessary deployment and authentication boundaries.
- **Consequences/evidence:** vehicle3d.js, vehicle_bridge.js, ASSETS.md and browser tests; local WebGL and installed Streamlit pass, not hosted/Safari/physical-device certification. TD-09 is preserved as the earlier proposal.

## TD-12 — Separate reviewed synthetic inputs from unchanged public report projections

**Status:** implemented and locally tested, 2026-11-29.

- **Problem:** hashes and summarized reports cannot reconstruct all records needed to place/select a vehicle.
- **Options:** private database fallback; fabricate component metadata in JavaScript; rewrite original snapshots; add fixed typed visual inputs tied to existing provenance.
- **Selected:** two bounded synthetic baseline entries in a new packaged artifact, a separate manifest and verification against the original target_records_sha256 for each existing sample.
- **Why:** no public/private database bridge, no secret/provider payload, preserved original sample hashes and auditable actual record mapping.
- **Trade-offs:** duplicated reviewed synthetic artifact data and regeneration checks; hashes detect drift, not malicious publisher authenticity. No dynamic private engineering exploration is added.
- **Rejected:** private fallback violates the public boundary; fabricated metadata violates engineering traceability; rewriting samples would invalidate existing evidence unnecessarily.
- **Consequences:** app/demo_scenarios.py, public_data visual artifacts and reproducibility tests; no MongoDB/auth changes. Expanding scenarios requires its later approved phase.

## TD-13 — Keep domain verdicts separate from presentation interaction

**Status:** implemented and locally tested, 2026-11-29.

- **Problem:** a visual highlight, decorative wheel or connected graph can be mistaken for an approved engineering conclusion.
- **Options:** frontend-inferred compatibility; decorative objects with invented records; Python-derived statuses plus explicit unavailable states and disclaimers.
- **Selected/why:** typed Python scene uses existing verify/vehicle/dependency outputs. Mesh selection returns only allowlisted IDs. Colors/text distinguish modeled checks, failure and missing/unassessed data; cyan selection never changes the domain status.
- **Trade-offs:** public samples expose no mechanical part records, so the layer is empty. Geometry cannot claim production fit, dynamics or telemetry. Green is not approval.
- **Rejected/consequences:** no new compatibility rule, database write or review authorization in JavaScript. Later comparison/impact overlays need explicit typed domain results and their own tests/approval.


## TD-14 — Read-only source/target adapter reuses the pure assessment engine

**Status:** implemented and locally tested, 2026-11-29 (completion mission Phase 2).

- **Problem:** comparison needs precise twin values, findings and exposure provenance without duplicating domain rules or exposing private records.
- **Options:** compare values/compatibility in JavaScript; add a new backend engine/API; adapt the existing pure assess/build_twin/compare_twins functions to the fixed synthetic pair.
- **Selected/why:** typed VehicleComparison/ComponentComparison; bounded detached datasets; an internal deterministic whole-record proposal supplies existing assessment paths, while actual compare_twins provides displayed differences. No persistence or approval is invoked.
- **Trade-offs:** the internal proposal is adapter input, not a user-submitted or authenticated engineering decision. Some BOM differences remain list-valued at their existing authoritative paths. Both full values and provenance remain inspectable.
- **Rejected/consequences:** frontend compatibility and anonymous private-DB fallback would violate established boundaries; a second engine is unnecessary. Future scenario editing needs its own approved phase. The current two public artifacts and all engineering fingerprints keep their contracts.

## TD-15 — Two scoped renderers, local camera sync, separate change and verdict channels

**Status:** implemented and real-browser tested, 2026-11-29.

- **Problem:** side-by-side comparison must be responsive, synchronized and truthful about change versus failure.
- **Options:** two independent Streamlit iframes with Python camera reruns; a rewritten frontend; two scoped existing renderer instances within one iframe.
- **Selected/why:** optional in-iframe position/target/preset synchronization avoids rerun traffic and feedback loops. Unique target-* DOM IDs, scoped selectors/CSS and at most two reused renderers preserve isolation and resource lifecycle. Narrow displays stack.
- **Trade-offs:** more careful DOM/CSS scoping is required. Tests caught a camera snapshot/position mismatch and screenshot review caught a second-view CSS defect, so regression assertions cover both. Windows Edge/touch emulation is not all-device acceptance.
- **Verdict decision:** existing rule status remains mesh fill; change/exposure uses outlines plus text, and removed members are explicit selectable ghosts. A connected graph or amber outline cannot assert incompatibility or approve a change.
- **Rejected/consequences:** Python camera round-trips add unnecessary reruns; repainting all changes as failures would mislead. New 3D scenarios, AI and playback remain separate gates.


## TD-16 — Bounded public scenarios over disposable synthetic copies

**Status:** implemented and locally tested, 2026-11-30.

- **Problem:** demonstrate meaningful what-if changes without public access to engineering databases or approval operations.
- **Options:** freeform uploads/patches; anonymous private execution endpoints; fixed typed scenarios with allowlisted controls and existing pure assessment.
- **Selected/why:** eight typed/versioned definitions, strict literal controls, copied packaged baselines, real assess/verify/compare outputs, baseline digest and reset. No HTTP/provider/DB operation is needed.
- **Trade-offs:** intentionally limited versions/revisions and one-fleet fixtures; no general engineering editor or persistent proposal management. Public CPU calculation is bounded but no new load/stress acceptance is claimed.
- **Rejected/consequences:** freeform/private routes would expand risk/scope. Only a separate mechanical/trace bundle is added; the original public projections/hashes remain unchanged. Future data/control expansion requires review/versioning.

## TD-17 — Explicit expected-release preview, never a replacement migration gate

**Status:** implemented and locally tested, 2026-11-30.

- **Problem:** a compatible software update can still violate exact source preservation; labelling it automatically approved would be false.
- **Options:** weaken twin comparison; claim every version delta incompatible; explicitly distinguish hypothetical updated source expectation from original-source migration.
- **Selected/why:** the compatible scenario uses an explicitly updated hypothetical reference for the record-check preview while original/proposed twins still show the delta. Other scenarios keep original expectation. Existing verification and migration code is untouched.
- **Trade-offs:** preview is deliberately incomplete: it cannot check source-row bindings, staging locks/digests, authorization, audit/publication or execute promotion. UI exposes those unchecked gates and approval=not_available.
- **Rejected/consequences:** silent target-drift exemptions and compatibility inferred from version/connectivity would weaken safeguards. Actual engineering approval still requires the existing authenticated workflow.

## TD-18 — Recorded runtime evidence before animated playback

**Status:** implemented locally; playback remains planned Phase 4.

- **Problem:** runtime sensor failure is supported by the existing SimPy model, but anonymous live simulation and invented fault propagation would exceed this phase's safe public boundary.
- **Options:** execute simulation per public click; invent physics; package a bounded reproducible existing trace and show its final recorded states.
- **Selected/why:** offline simulate(ticks=5,fault_at=2), manifest and baseline association, typed bounded events, exact hardware-function mapping. No software failure is inferred and no configuration finding/fingerprint is rewritten.
- **Trade-offs:** one recorded fault/timing example, not real telemetry, physics or a general runtime evaluator. Passing configuration checks and failing recorded behavior are presented separately.
- **Rejected/consequences:** fabricated animation or treating recorded runtime failure as an unexecuted migration gate would mislead. Phase 4 may animate these actual events after approval; Phase 3 has no play/pause/timeline controls or live LLM.


### TD-18 clarification — 2026-12-01

A baseline digest containing multiple variants is insufficient trace applicability. The recorded variant
is explicitly carried in ScenarioResult; touring remains unassessed even if its hardware IDs/functions
match standard. A unit regression and actual installed Streamlit acceptance verify this boundary.


## TD-19 — Browser-local playback of backend-precomputed recorded frames

**Status:** implemented and locally browser/package tested, 2026-12-01; supersedes TD-18's planned playback gate.

- **Problem:** interactive replay must not call private simulation endpoints or synthesize engineering states in JavaScript.
- **Options:** Python rerun per animation frame; public live simulation; browser-local clock over typed frames from existing recordings.
- **Selected/why:** separate versioned normal/failure artifacts built offline from existing simulate, checked loader/baseline binding and precomputed frame/evidence payload; the local controller only selects time frames. Existing Streamlit/Three.js boundary is retained.
- **Trade-offs:** two fixed cases and one variant; no arbitrary live experiment/time-rate claim. Full iframe recreation resets local playback. Additional JS lifecycle/cancellation/package tests are needed.
- **Rejected/consequences:** per-frame Python/HTTP would be wasteful; a second simulator or live public execution would expand scope/security. No dependencies or private/auth/engineering gates changed. Future live-model/provider work remains separately approved.

## TD-20 — Evidence-bound state changes and illustrative route highlighting

**Status:** implemented and tested, 2026-12-01.

- **Problem:** animation can falsely imply physical braking, packet transport, compatibility or software failure absent from the model.
- **Options:** invented physics/travel pulses; color everything affected; show recorded hardware states and cautiously supported declared-route highlights with explicit limits.
- **Selected/why:** exact event/record association, precomputed latest-state frames, matching same-time observed model reads, possible path from declared topology, stable event IDs/source pointers. Highlighted lines have no invented transit duration; only actual FAILED/DEGRADED events change runtime appearance.
- **Trade-offs:** a possible route is not measured routing; software/context runtime remains unassessed. Configuration status and replay state are separate, so a verified configuration can have recorded failure. Outlines through decorative body improve readability without claiming CAD placement.
- **Rejected/consequences:** model version/variant outside these artifacts fails closed. Recorded paths do not infer compatibility or authorize change. Existing Source/Target fingerprints and migration/publication decisions remain untouched.


## TD-21 — Explicit archived finding links, not invented recommendation associations

**Status:** implemented and AppTest-tested, 2026-12-01; live AI acceptance incomplete.
**Problem:** public snapshots contain generic recommendations but no per-recommendation record mapping.
**Options:** infer IDs from prose; alter archived artifacts; reuse explicit finding affected_records.
**Selected:** explicit findings intersected with actual selected-scene records. The panel states it is an
offline precomputed example. No archived hashes or schemas change.
**Why:** traceable links preserve provenance and cannot pretend generic prose targets a component.
**Trade-offs:** recommendations themselves cannot select records; findings can. Out-of-view records are
not linkable. Native WebGL/hosted acceptance remains unverified.
**Consequences:** a future recommendation-link feature needs an explicit validated backend contract.

## TD-22 — Preserve failed live verification rather than relax output contracts

**Status:** observed partial verification, 2026-12-01.
**Problem:** existing local llama3:latest returned no usable evidence in the live smoke.
**Options:** fabricate fallback evidence, relax schema/citations, or retain failure and investigate boundedly.
**Selected:** retain strict contracts; one extraction and one planning diagnostic. Extraction was typed,
planning failed validation; exact rejected field was not captured. No new provider/framework/dependency.
**Trade-offs:** Phase 5 remains incomplete; mocked tests cannot fill the live acceptance gap.
**Future consequences:** a suitable configuration/model must pass actual bounded live mapping,
investigation, synthesis, repair and escalation tests before claiming completion. Installation or external
credentials require manual setup per the mission; never document secrets or hidden reasoning.


## TD-23 — Explain the runtime contract rather than relax it

**Status:** prompt correction implemented; live results recorded separately, 2026-12-01.
**Problem:** a real local reproduction returned calls[0] = verify with entity_id=F0000-brake.
ToolCall.arguments rejected it correctly. JSON schema alone omitted the Python cross-field rule.
**Options:** remove entity validation; silently strip the argument; redesign schemas as unions; or explain
the existing contract in the prompt.
**Selected:** explicit argument rules and examples, plus conditional extraction needs. Preserve exact
rejection in a regression test. This is the smallest extension to the existing provider architecture.
**Why:** rewriting or silently correcting the model's action would obscure an invalid plan. A schema
redesign would affect contracts beyond this focused fix.
**Trade-offs:** prompts cannot guarantee valid behavior. Pydantic, deterministic execution, bounded
attempts, citations and human authorization remain necessary. A CPU-local model may still fail supported
workflows; no success is inferred from an improved prompt.
**Consequences:** retain measured failures and actual outputs; distinguish generated synthetic live calls
from mocked regression tests. Never infer the missing original raw response from a later reproduction.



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

Decision: preserve the verifier and classify the exact failure path. Options rejected: increasing leeway,
loosening types/lifetime, logging claims or changing provider configuration on a guess. Fixed-message
matching is limited to pinned PyJWT and produces static labels only. Trade-off: dependency-sensitive
classification and first-failure-only reporting; future upgrades require regression checks. Consequence:
the production diagnosis remains pending a new hosted event; security remains fail closed throughout.
