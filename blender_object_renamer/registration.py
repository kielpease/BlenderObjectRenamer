"""Explicit ordered registration and reverse cleanup for this tool only."""

from contextlib import ExitStack
import bpy
import bpy.utils.previews
from pathlib import Path
from . import ui
from ._shared import floating, ui as window_ui

_resources = None


def register():
    global _resources
    if _resources is not None:
        return
    with ExitStack() as resources:
        previews = bpy.utils.previews.new()
        resources.callback(bpy.utils.previews.remove, previews)
        previews.load('rename', str(Path(__file__).with_name('rename.svg')), 'IMAGE')
        window_ui.rename_icon = previews['rename'].icon_id
        resources.callback(setattr, window_ui, 'rename_icon', 0)
        for cls in (*window_ui.CLASSES, *ui.CLASSES):
            bpy.utils.register_class(cls)
            resources.callback(bpy.utils.unregister_class, cls)
        bpy.app.handlers.load_pre.append(floating.on_load)
        resources.callback(bpy.app.handlers.load_pre.remove, floating.on_load)
        bpy.app.handlers.load_post.append(floating.after_load)
        resources.callback(bpy.app.handlers.load_post.remove, floating.after_load)
        for handlers in (bpy.app.handlers.undo_post, bpy.app.handlers.redo_post):
            handlers.append(floating.after_history)
            resources.callback(handlers.remove, floating.after_history)
        resources.callback(floating.close_all)
        floating.after_load()
        _resources = resources.pop_all()


def unregister():
    global _resources
    if _resources is not None:
        resources, _resources = _resources, None
        resources.close()
