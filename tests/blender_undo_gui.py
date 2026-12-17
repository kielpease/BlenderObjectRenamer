"""Verify one-step Undo/Redo of the independent Renamer's native Apply action."""

from pathlib import Path
from zipfile import ZipFile
from runpy import run_path
import importlib
import json
import sys
import traceback
import bpy

ROOT = Path(__file__).resolve().parents[1]
destination = ROOT / 'dist/renamer-undo'
current_archive = run_path(str(ROOT / 'scripts/build_addon.py'))['build']()
with ZipFile(current_archive) as archive:
    assert all(name.startswith('blender_object_renamer/') and '..' not in Path(name).parts for name in archive.namelist())
    archive.extractall(destination)
sys.path.insert(0, str(destination))
module = importlib.import_module('blender_object_renamer')
module.register()
host = importlib.import_module('blender_object_renamer._shared.floating')
window = bpy.context.window
area = next(a for a in window.screen.areas if a.type == 'VIEW_3D')
region = next(r for r in area.regions if r.type == 'WINDOW')
original_name = window.view_layer.objects.active.name
for index in range(19):
    obj = bpy.data.objects.new(f'Original {index:02}', bpy.data.meshes.new(f'Fixture {index:02}'))
    window.scene.collection.objects.link(obj)
    obj.select_set(True)
original_names = sorted(obj.name for obj in bpy.context.selected_objects)
phase = 0


def tick():
    global phase
    try:
        with bpy.context.temp_override(window=window, area=area, region=region):
            if phase == 0:
                bpy.ops.ed.undo_push(message='Before standalone rename')
                assert bpy.ops.blender_object_renamer.open('INVOKE_DEFAULT') == {'FINISHED'}
            elif phase == 1:
                panel = next(w for w in bpy.context.window_manager.windows if w.as_pointer() in host._windows)
                panel_area = panel.screen.areas[0]
                with bpy.context.temp_override(window=panel, area=panel_area,
                        region=next(r for r in panel_area.regions if r.type == 'WINDOW')):
                    owner = host._windows[panel.as_pointer()]['owner']
                    assert len(owner.entries) == 20
                    assert owner.entries[0].original_name == original_name
                    owner.base_name, owner.prefix, owner.suffix, owner.start_number = 'Bad', 'Leroy', 'Brown', 1
                    # Changing the source selection must require a refreshed preview.
                    changed = next(obj for obj in window.view_layer.objects if obj.name == 'Original 00')
                    changed.select_set(False)
                    assert bpy.ops.blender_object_renamer.apply_panel() == {'CANCELLED'}
                    assert sorted(obj.name for obj in window.view_layer.objects if obj.select_get()) == [n for n in original_names if n != changed.name]
                    assert bpy.ops.blender_object_renamer.refresh_selection() == {'FINISHED'}
                    assert len(owner.entries) == 19
                    changed.select_set(True)
                    assert bpy.ops.blender_object_renamer.refresh_selection() == {'FINISHED'}
                    assert owner.prefix == 'Leroy' and len(owner.entries) == 20
                    selected = [obj for obj in window.view_layer.objects if obj.select_get()]
                    for obj in selected:
                        obj.select_set(False)
                    assert bpy.ops.blender_object_renamer.refresh_selection() == {'FINISHED'}
                    assert len(owner.entries) == 0
                    assert bpy.ops.blender_object_renamer.apply_panel() == {'CANCELLED'}
                    for obj in selected:
                        obj.select_set(True)
                    assert bpy.ops.blender_object_renamer.refresh_selection() == {'FINISHED'}
                    assert bpy.ops.blender_object_renamer.apply_panel() == {'FINISHED'}
                assert window.view_layer.objects.active.name == 'LeroyBadBrown_001'
                assert sorted(obj.name for obj in bpy.context.selected_objects) == [f'LeroyBadBrown_{i:03}' for i in range(1,21)]
            elif phase == 2:
                assert not host._windows
                assert bpy.ops.ed.undo() == {'FINISHED'}
                assert sorted(obj.name for obj in bpy.context.selected_objects) == original_names
                assert bpy.ops.ed.redo() == {'FINISHED'}
                assert window.view_layer.objects.active.name == 'LeroyBadBrown_001'
            elif phase == 3:
                assert not host._canvases
                module.unregister()
                assert not any(text.get(host.CANVAS_MARKER) for text in bpy.data.texts)
                report = {'passed': True, 'blender': bpy.app.version_string, 'one_step_undo_redo': True}
                (ROOT / 'dist/standalone-renamer-undo.json').write_text(json.dumps(report, indent=2))
                print('STANDALONE_RENAMER_UNDO_PASSED', report, flush=True)
                bpy.ops.wm.quit_blender()
                return None
        phase += 1
        return 2
    except Exception as error:
        traceback.print_exc()
        (ROOT / 'dist/standalone-renamer-undo.json').write_text(json.dumps({'passed': False, 'error': repr(error)}))
        bpy.ops.wm.quit_blender()
        return None


bpy.app.timers.register(tick, first_interval=3)
