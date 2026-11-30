"""Independent selected-object rename UI and native undoable command."""

import bpy
from ._shared import floating
from .actions import selected_editable, rename_selected


class BLENDERTOOLBAR_RENAMER_OT_rename_selected(bpy.types.Operator):
    bl_idname = 'blender_object_renamer.open'
    bl_label = 'Rename Selected Objects'
    bl_options = {'REGISTER', 'UNDO'}

    base_name: bpy.props.StringProperty(name='Name', maxlen=63)
    cancel = floating.cancel_window
    modal = floating.modal

    @classmethod
    def poll(cls, context):
        return context.mode == 'OBJECT' and bool(selected_editable(context))

    def invoke(self, context, event):
        opening = floating.begin(self, context)
        if opening is not None:
            return opening
        with floating.invocation_context(context) as source:
            objects = selected_editable(source)
            active = source.active_object
            self.base_name = active.name if active in objects else objects[0].name
        return floating.show(self, context, width=360, confirm_text='Rename')

    def draw(self, context):
        self.layout.prop(self.properties, 'base_name')
        try:
            with floating.invocation_context(context) as source:
                count = len(selected_editable(source))
        except ValueError as error:
            self.layout.label(text=str(error), icon='ERROR')
            return
        if count > 1:
            self.layout.label(text=f'{count} objects: Name_001, Name_002, ...')

    @floating.close_on_finish
    def execute(self, context):
        try:
            with floating.invocation_context(context) as source:
                error = rename_selected(source, self.base_name)
            if error:
                self.report({'WARNING'}, error)
                return {'CANCELLED'}
            return {'FINISHED'}
        except ValueError as error:
            self.report({'WARNING'}, str(error))
            return {'CANCELLED'}

CLASSES = (BLENDERTOOLBAR_RENAMER_OT_rename_selected,)
