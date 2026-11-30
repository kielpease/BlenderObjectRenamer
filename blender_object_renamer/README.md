# Blender Object Renamer

Independent Blender add-on, development version 0.1.4. BlenderToolbar is optional.

Build from the repository root:

```powershell
python scripts/build_tools.py --tool object_renamer
```

Install the resulting ZIP from `dist/tools/` through Blender Preferences > Add-ons
> Install from Disk, then enable **Blender Object Renamer**. Use F3 to find the tool's command.
The shared window host is bundled inside the ZIP; no separate library installation
is needed. Source files in this folder are composed with `tools/shared/` by the
build script, so build the ZIP before installing.

Close its floating window with X or Escape. Windows uses a compact initial frame;
other platforms retain the source editor's initial window size. On Windows, native titles identify the tool and hidden editor reveal arrows
are removed. Window positions are session-only. Target: Blender 5.2.4 LTS;
actual runtime verification and limitations are recorded in the repository docs.

This is an independent development package, not a newly approved stable/public
release. Overall project licensing and public distribution remain to be settled.

## Use and development

F3 command: **Rename Selected Objects**. Operator: `blender_object_renamer.open`.

Object Mode is required. A single selected editable object receives the entered
name. Multiple selected editable objects receive Name_001, Name_002, etc., active
object first. Unselected objects are unchanged. The Rename button applies an
undoable Blender command; X or Escape dismisses an unapplied name.

Develop naming policy in `actions.py`, UI fields and commands in `ui.py`, and
resource lifecycle in `registration.py`.

## 0.1.4 window polish

Windows caption names match the tool. Hidden editor header/footer/sidebar reveal
arrows are removed with Blender's public fullscreen-area mode inside the floating
OS frame. Source workspace geometry and global region-toggle preferences remain
unchanged. X/Escape and normal controls stay available. Title updates are scoped
to owned native frames, and file-load recovery cleans marked temporary screens.
The shared runtime remains privately bundled; BlenderToolbar is optional.

## Affixes, numbering and object list (0.1.4)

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
