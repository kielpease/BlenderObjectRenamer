# Initial validation

## 0.1.17 window host continuation — 2026-12-17

Verified on Windows, Blender 5.2.5 LTS (`5f2fd03c4701`). The parentless
`wm.window_new_main` host preserves the source scene/View Layer. Existing
background runtime, four naming tests, and current-archive Undo/Redo GUI checks
passed. Combined toolbar testing with RenderViewPRO passed actual Spacebar focus
cycles with windows opened before/inside focus. Fresh-profile tests dismiss the
startup splash. No stable promotion or remote publication is included.

## Earlier verification

Verified on Blender 5.2.5 LTS (5f2fd03c4701), Windows. The source package identified
in ORIGIN.json passed repeated independent registration with BlenderToolbar absent,
combined registration of all three extracted tools, and toolbar optional routing
with fallback and unchanged layouts. GUI checks covered independent windows,
materials and pinned graph selection preservation, both render engines, selected
rename, scoped disable/Escape/pending cleanup, and one-step rename Undo/Redo with
restored temporary canvas cleanup. No installed toolbar is required to use this
project. Export changes only development/build documentation, not Python payloads.

Unverified: exact Blender 5.2.4, other platforms, wider monitor/DPI combinations
and exhaustive modes/operators. Public license/distribution acceptance and stable
promotion are not implied by these development checks.

## 0.1.1 verification

On Blender 5.2.5 LTS (5f2fd03c4701), this project's GUI test verifies the native
tool title, repair after an intentional caption reset, fullscreen-area state,
collapsed header/footer/sidebar, unchanged source screen/areas and global region
visibility-toggle preference, and close-X cleanup. Combined tool and toolbar
fallback GUI checks pass. Renamer's one-step Undo/Redo check also passes.

## Object Renamer 0.1.2 verification

Actual runtime: Blender 5.2.5 LTS (5f2fd03c4701), Windows. Three pure naming tests
passed affixes, spacing, counter zero, rollover beyond 999, optional single-object
numbering and invalid input. Factory runtime passed independent registration,
batch naming, unaffected unselected names and single numbering. The built-tools
runtime passed independence and optional toolbar routing with versions Material
Browser 0.1.1, Render Controls 0.1.2 and Renamer 0.1.2.

The independent GUI lifecycle check passed. The built Renamer Apply test passed
a 20-object affixed batch starting at 10, a rejected stale selection, refresh
without losing fields, an empty refreshed selection and one-step Undo/Redo of
the entire batch. Visual inspection confirmed Current/Proposed columns and native
scrolling beyond the first eight rows. No user scene was modified by these tests.
Exact Blender 5.2.4 and broader DPI/monitor coverage remain unverified.

## Object Renamer 0.1.3 verification

Blender 5.2.5 LTS (5f2fd03c4701), Windows: four pure naming tests passed including
LeroyBadBrown.001/.002, legacy underscore-before-suffix output, no separator,
counter rollover and invalid format rejection. Independent runtime passed exact
example execution and the legacy choice; built-package registration/routing passed.
The GUI lifecycle and 20-object Apply/Refresh/empty-selection/Undo/Redo checks passed
with LeroyBadBrown.001 through .020. Preview and execution share the same formatter.
The window grows by 50 pixels to accommodate the two new selectors. Exact 5.2.4
and broader DPI coverage remain unverified.

## Scene separators and live material browser verification

Blender 5.2.5 LTS (5f2fd03c4701), Windows. Object Renamer 0.1.4 defaults to
underscore; the 20-object batch/Refresh/empty-selection/one-step Undo/Redo GUI
check passed. Four pure naming tests and the independent runtime checks passed.
Render Controls 0.1.3 passed three pure output-template tests, native frame_path
expansion with extensions and explicit padding, PNG selection, and saved/reloaded
EXR format plus separator preservation. Actual tiny EEVEE/Cycles queue renders
passed underscore custom frames, dot-separated scene-range frames and no-separator
output, while preserving camera-lock/restoration and stop/cancel-handler checks.

Material Browser 0.1.2 passed original-tree editing, switching without source
selection or active-slot changes, visible sidebar category, scene/unused lists,
Refresh, separate windows, deferred Undo/Redo identity repair and disable preserving
native editors. Visual inspection with 16 materials confirmed readable list names
beside the original live graph. The combined built-package registration/routing
and GUI suites passed; per-tool caches, timers and handlers remain isolated.
Only disposable scenes were used. Exact 5.2.4 and broader DPI/platform coverage
remain unverified. Stable and the approved portable layout snapshot are unchanged.

## Stable promotion — 2026-12-17

Owner-approved 0.1.17 stable archive: `blender_object_renamer-0.1.17.zip`.
SHA256: `d3af171a8b44a034804e3be8dbfe032669f9efe1285ba75b2897aff609ce4370`. The tested source is unchanged by promotion.
