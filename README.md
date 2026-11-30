# BlenderObjectRenamer

Independent Blender add-on, development version 0.1.0. No BlenderToolbar or
separate library installation is required. Shared window support is vendored
inside `blender_object_renamer/_shared/` and can be maintained within this project.

## Build and install

```powershell
python scripts/build_addon.py
```

Install `dist/blender_object_renamer-0.1.0.zip` through Blender Preferences > Add-ons >
Install from Disk, then enable the add-on. Press F3 and search for **Rename Selected Objects**.
Save your work and restart Blender after replacing an installed version.

## Use and development


F3 command: **Rename Selected Objects**. Operator: `blender_object_renamer.open`.

Object Mode is required. A single selected editable object receives the entered
name. Multiple selected editable objects receive Name_001, Name_002, etc., active
object first. Unselected objects are unchanged. The Rename button applies an
undoable Blender command; X or Escape dismisses an unapplied name.

Develop naming policy in `actions.py`, UI fields and commands in `ui.py`, and
resource lifecycle in `registration.py`.

`config.py` owns stable identifiers and initial window size. `_shared/` owns native
window lifecycle, source context checks, and compact Windows frame sizing. Keep
the operator namespace stable so toolbar launchers and other integrations work.
Window positions are session-only. Native titles remain Text Editor. X or Escape
closes the panel; live scene settings are not reverted. Other platforms keep the
source editor's initial frame size, and manual resizing does not reflow the UI.

## Verification

```powershell
blender --background --factory-startup --python-exit-code 1 --python tests/blender_runtime.py
blender --factory-startup --python-exit-code 1 --python tests/blender_gui.py
```

Initial extraction passed integration and GUI checks on Blender 5.2.5 LTS
(5f2fd03c4701). Target Blender 5.2.4 LTS remains unverified. See VALIDATION.md.
These are development packages; public licensing/distribution and stable release
acceptance remain separate decisions. No license grant is invented by this export.
