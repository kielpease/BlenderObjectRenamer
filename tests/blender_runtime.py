"""Run with Blender --background --factory-startup --python-exit-code 1."""
from pathlib import Path
import importlib
import sys
import bpy

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = 'blender_object_renamer'
sys.path.insert(0, str(ROOT))
module = importlib.import_module(PACKAGE)
assert Path(module.__file__).resolve().parent == ROOT / PACKAGE
for _ in range(3):
    module.register()
    assert getattr(getattr(bpy.ops, PACKAGE), 'open').get_rna_type()
    module.unregister()
    host = importlib.import_module(PACKAGE + '._shared.floating')
    assert not host._windows and not host._canvases
    assert not bpy.app.timers.is_registered(host._maintain)
    assert host.on_load not in bpy.app.handlers.load_pre
    assert host.after_history not in bpy.app.handlers.undo_post
assert 'blender_toolbar' not in sys.modules
module.register()
assert 'entries' in bpy.ops.blender_object_renamer.open.get_rna_type().properties
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name='Independent Rename') == {'FINISHED'}
assert bpy.context.active_object.name == 'Independent Rename'
active = bpy.context.active_object
other = bpy.data.objects.new('A selected second', bpy.data.meshes.new('Renamer fixture'))
bpy.context.scene.collection.objects.link(other)
other.select_set(True)
untouched = bpy.data.objects.new('Untouched', other.data)
bpy.context.scene.collection.objects.link(untouched)
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name='Chair', prefix='SM_',
                                        suffix='_low', start_number=10) == {'FINISHED'}
assert active.name == 'SM_Chair_low_010'
assert other.name == 'SM_Chair_low_011' and untouched.name == 'Untouched'
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name=' ') == {'CANCELLED'}
assert active.name == 'SM_Chair_low_010'
other.select_set(False)
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name='Chair', prefix='SM_',
    suffix='_high', start_number=999, number_single=True) == {'FINISHED'}
assert active.name == 'SM_Chair_high_999'
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name='Bad', prefix='Leroy',
    suffix='Brown', start_number=1, number_single=True, separator='DOT') == {'FINISHED'}
assert active.name == 'LeroyBadBrown.001'
assert bpy.ops.blender_object_renamer.open('EXEC_DEFAULT', base_name='Chair', prefix='SM_',
    suffix='_low', start_number=10, number_single=True, number_position='BEFORE_SUFFIX',
    separator='UNDERSCORE') == {'FINISHED'}
assert active.name == 'SM_Chair_010_low'
module.unregister()
print('INDEPENDENT_RUNTIME_PASSED', PACKAGE, bpy.app.version_string)
