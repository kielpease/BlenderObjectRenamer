# BlenderObjectRenamer

Independent Blender add-on, stable beta version 0.1.19. No BlenderToolbar or
separate library installation is required. Shared window support is vendored
inside `blender_object_renamer/_shared/` and can be maintained within this project.

## Build and install

```powershell
python scripts/build_addon.py
```

Install [blender_object_renamer-0.1.19.zip](stable/blender_object_renamer-0.1.19.zip) through Blender Preferences > Add-ons >
Install from Disk, then enable the add-on. Press F3 and search for **Rename Selected Objects**.
Save your work and restart Blender after replacing an installed version.

## Use and development


F3 command: **Rename Selected Objects**. Operator: `blender_object_renamer.open`.
On Windows, the first Renamer window is centered over Blender. Invoking the
command again requests focus without moving it. Other platforms reuse it without
opening another copy.

Object Mode is required. A single selected editable object receives the entered
name. Multiple selected editable objects receive Name_001, Name_002, etc., active
object first. Unselected objects are unchanged. The Rename button applies an
undoable Blender command; X or Escape dismisses an unapplied name.

Develop naming policy in `actions.py`, UI fields and commands in `ui.py`, and
resource lifecycle in `registration.py`.

`config.py` owns stable identifiers and initial window size. `_shared/` owns native
window lifecycle, source context checks, and compact Windows frame sizing. Keep
the operator namespace stable so toolbar launchers and other integrations work.
Window positions are session-only. Windows titles identify the tool and editor reveal arrows are removed. X or Escape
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

## 0.1.11 window polish

Windows caption names match the tool. Hidden editor header/footer/sidebar reveal
arrows are removed with Blender's public fullscreen-area mode inside the floating
OS frame. Source workspace geometry and global region-toggle preferences remain
unchanged. X/Escape and normal controls stay available. Title updates are scoped
to owned native frames, and file-load recovery cleans marked temporary screens.
The shared runtime remains privately bundled; BlenderToolbar is optional.

## Affixes, numbering and object list (0.1.11)

Prefix and Suffix are literal text. The batch format is
`prefix + base name + suffix + _number`, for example `LeroyBadBrown_001`.
**Number Position** chooses Before Suffix or After Suffix (default).
**Number Separator** chooses underscore (default), dot or none.
Before Suffix with underscore retains the earlier `SM_Chair_010_low` style.
Starting Number defaults to 1, accepts 0 through 1,000,000,000 and uses at least
three digits. A single object keeps its unnumbered name unless **Number Single
Object** is enabled. Active object comes first; the remaining editable selected
objects follow alphabetically.

The vertical list shows Current Name and Proposed Name with eight visible rows
and a scrollbar for larger selections. Editing naming fields updates the preview.
List highlighting does not change the scene selection. **Refresh** reads the
source selection again and keeps the naming fields. Apply checks that object
identities, names and order still match the preview; refresh after selection or
name changes. Empty/invalid input does not rename anything or close the panel.
Blender may adjust duplicate or overlong names using its native naming rules.
Only selected editable object names change; object data names are unaffected.
A successful batch remains one Undo/Redo step. The toolbar's bundled fallback
keeps its earlier controls when the independent Renamer is disabled.

## Approved stable snapshot

Version 0.1.19 promoted on 2026-12-23 with owner approval. Download the ZIP and checksum in [stable/](stable/README.md).
The repository remains private. Runtime verification used Blender 5.2.5 LTS;
exact 5.2.4 remains unverified.

## Popup separation in 0.1.18

The popup now ends with a larger gap, divider, and Blender Output Properties
heading to distinguish the Rename controls from Blender's default Format panels.
The footer applies only to the shared Properties host. See [CHANGELOG.md](CHANGELOG.md).
The 0.1.18 and 0.1.17 ZIPs remain available for rollback.
