# Vehicle component assets — Phase 1 (2026-11-29)

The generic passenger body, windows, chassis, interior blocks, wheels, record markers and grid are
procedural geometry authored in `vehicle3d.js` during AI-assisted development. No OEM/CAD model,
downloaded vehicle mesh, image texture, glTF or GLB is used. Positions are illustrative, not measurements.
Body/chassis/wheels have no record ID and cannot be selected as engineering records.

Selectable boxes represent actual hardware records, spheres software records and floating octahedra
context records (for example BOM/platform/variant). Explicit missing references remain labeled unavailable.
Markers and dependency lines use `dashboard/vehicle_scene.py`; colors never authorize engineering changes.
The current public snapshots contain no typed mechanical parts/assemblies. That layer honestly reports
no modeled components rather than attaching fabricated metadata to wheels or suspension.

## Third-party library

- Package: **Three.js 0.181.2**, including matching OrbitControls.
- Source: `https://registry.npmjs.org/three/-/three-0.181.2.tgz`.
- License: MIT, copyright notice and permission retained in `vendor/LICENSE.txt`.
- Included distribution files: `three.module.js`, `three.core.js`, `OrbitControls.js`, `LICENSE.txt`.
- The module/core relative import and the OrbitControls `three` import resolve locally using the HTML
  import map. There is no runtime CDN dependency or frontend build/package-manager prerequisite.
- Archive and individual file SHA-256 values are recorded in `vendor/versions.json`; unit and installed
  package checks verify the file hashes. Updating requires reviewing/pinning all matching files together.

These hashes detect packaging drift; they are not a digital signature or engineering approval. The local
browser tests serve only packaged code and synthetic fixtures. No credentials are passed to the iframe.

## Runtime and fallback

The renderer caps device pixel ratio at 1.5 and renders on interaction/resize/data updates rather than an
idle animation loop. Changed scene meshes/materials are disposed; page teardown releases controls and
the renderer. These choices bound work for this small scene, not arbitrary fleet-scale performance.
An initial WebGL/module load failure shows the existing selectable, keyboard-accessible SVG. The private
2D workspace continues to send SVG to the same bridge. Actual hosted/mobile-device acceptance remains
separate from local Chromium desktop and touch-emulation evidence.

## Phase 3 extension — 2026-11-30

The two archived sample projections above remain unchanged. A separate typed, integrity-checked scenario
bundle now adapts the existing mechanical fixture (mount/front/chassis/BOM) and a recorded existing SimPy
trace. Mechanical records use illustrative markers; their coordinates are not CAD placements or physical
installations. No OEM asset, texture or new vendor dependency was introduced. Runtime overlay colors are
explicitly labelled recorded behavior, separate from configuration verification. They cannot approve a change.


## Phase 4 recorded playback — 2026-12-01

The local playback.js controller and separate playback JSON/manifest add no external vendor/asset dependency.
Both recordings come from the existing SimPy model over the exact checked synthetic baseline. Frames,
record/evidence IDs and possible declared topology routes are Python-derived; the UI does not invent
physics, packet travel timing or software runtime behavior. The new browser loop runs only during replay
and is canceled on pause/end/exit/teardown. No body/wheel physics animation or OEM/CAD claim is added.
