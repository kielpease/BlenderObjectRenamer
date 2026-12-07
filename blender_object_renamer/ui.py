"""Independent selected-object rename UI with a scrollable native preview list."""

import bpy
from ._shared import floating
from .actions import ordered_selection, rename_selected
from .naming import proposed_name

SEPARATORS = {'DOT': '.', 'UNDERSCORE': '_', 'NONE': ''}


def _objects(context, name):
    if not name:
        return ordered_selection(context)
    obj = context.scene.objects.get(name)
    if obj is None or not obj.is_editable:
        raise ValueError('Choose an editable object in the source scene')
    return [obj]


def refresh_selection(owner, context):
    """Refresh the explicit preview snapshot outside drawing."""
    with floating.invocation_context(context) as source:
        objects = _objects(source, owner.object_name)
        if objects and not owner.base_name:
            owner.base_name = objects[0].name
        owner.entries.clear()
        for obj in objects:
            item = owner.entries.add()
            item.object_id, item.original_name = str(obj.as_pointer()), obj.name
        owner.selected = min(owner.selected, max(0, len(objects) - 1))


class BLENDERTOOLBAR_RENAMER_PG_entry(bpy.types.PropertyGroup):
    object_id: bpy.props.StringProperty(options={'HIDDEN', 'SKIP_SAVE'})
    original_name: bpy.props.StringProperty(options={'HIDDEN', 'SKIP_SAVE'})


class BLENDERTOOLBAR_RENAMER_UL_objects(bpy.types.UIList):
    def draw_item(self, context, layout, data, item, icon, active_data, active_propname, index):
        row = layout.split(factor=0.45)
        row.label(text=item.original_name, icon='OBJECT_DATA')
        try:
            preview = proposed_name(data.base_name, data.prefix, data.suffix,
                                    data.start_number, index, len(data.entries), data.number_single,
                                    data.number_position, SEPARATORS[data.separator])
        except ValueError:
            preview = '(Enter a base name)'
        row.label(text=preview)


class BLENDERTOOLBAR_RENAMER_OT_refresh(bpy.types.Operator):
    bl_idname = 'blender_object_renamer.refresh_selection'
    bl_label = 'Refresh Selection'
    bl_description = 'Update the object list from the source window selection; keep naming fields'

    def execute(self, context):
        entry = floating._windows.get(context.window.as_pointer())
        if not entry or 'owner' not in entry:
            return {'CANCELLED'}
        try:
            refresh_selection(entry['owner'], context)
        except ValueError as error:
            self.report({'WARNING'}, str(error))
            return {'CANCELLED'}
        return {'FINISHED'}


class BLENDERTOOLBAR_RENAMER_OT_rename_selected(bpy.types.Operator):
    bl_idname = 'blender_object_renamer.open'
    bl_label = 'Rename Selected Objects'
    bl_options = {'REGISTER', 'UNDO'}

    base_name: bpy.props.StringProperty(name='Base Name', maxlen=63)
    prefix: bpy.props.StringProperty(name='Prefix', maxlen=63)
    suffix: bpy.props.StringProperty(name='Suffix', maxlen=63)
    start_number: bpy.props.IntProperty(name='Starting Number', default=1, min=0, max=1000000000)
    number_single: bpy.props.BoolProperty(name='Number Single Object', default=False)
    number_position: bpy.props.EnumProperty(name='Number Position', default='AFTER_SUFFIX', items=(
        ('AFTER_SUFFIX', 'After Suffix', 'Prefix + base name + suffix + number'),
        ('BEFORE_SUFFIX', 'Before Suffix', 'Prefix + base name + number + suffix')))
    separator: bpy.props.EnumProperty(name='Number Separator', default='UNDERSCORE', items=(
        ('DOT', 'Dot (.)', 'Name.001'),
        ('UNDERSCORE', 'Underscore (_)', 'Name_001'),
        ('NONE', 'None', 'Name001')))
    entries: bpy.props.CollectionProperty(type=BLENDERTOOLBAR_RENAMER_PG_entry, options={'HIDDEN', 'SKIP_SAVE'})
    selected: bpy.props.IntProperty(default=0, options={'HIDDEN', 'SKIP_SAVE'})
    object_name: bpy.props.StringProperty(name='Scene Object', options={'SKIP_SAVE'})
    cancel = floating.cancel_window
    modal = floating.modal

    @classmethod
    def poll(cls, context):
        return floating.is_panel(context, cls.bl_idname) or (
            context.mode == 'OBJECT')

    def invoke(self, context, event):
        opening = floating.begin(self, context)
        if opening is not None:
            return opening
        with floating.invocation_context(context) as source:
            objects = ordered_selection(source)
            if objects and not self.properties.is_property_set('base_name'):
                self.base_name = objects[0].name
        refresh_selection(self, context)
        return floating.show(self, context, width=560, confirm_text='Rename Objects')

    def draw(self, context):
        layout = self.layout
        layout.prop_search(self.properties, 'object_name', context.scene, 'objects')
        layout.prop(self.properties, 'prefix')
        layout.prop(self.properties, 'base_name')
        layout.prop(self.properties, 'suffix')
        numbering = layout.row(align=True)
        numbering.prop(self.properties, 'start_number')
        if len(self.entries) == 1:
            numbering.prop(self.properties, 'number_single')
        layout.prop(self.properties, 'number_position')
        layout.prop(self.properties, 'separator')
        row = layout.row()
        row.label(text=f'{len(self.entries)} object(s) in preview')
        row.operator('blender_object_renamer.refresh_selection', text='Refresh Preview', icon='FILE_REFRESH')
        headers = layout.split(factor=0.45)
        headers.label(text='Current Name')
        headers.label(text='Proposed Name')
        layout.template_list('BLENDERTOOLBAR_RENAMER_UL_objects', '', self.properties,
                             'entries', self.properties, 'selected', rows=8, maxrows=8)
        layout.label(text='Pick a scene object or clear the picker to use viewport selection.')
        layout.label(text='Blender resolves duplicate/long names. Refresh after changing selection.')

    def execute(self, context):
        try:
            entry = floating._windows.get(context.window.as_pointer())
            with floating.invocation_context(context) as source:
                objects = _objects(source, self.object_name)
                if entry and 'owner' in entry:
                    expected = [(item.object_id, item.original_name) for item in entry['owner'].entries]
                    actual = [(str(obj.as_pointer()), obj.name) for obj in objects]
                    if expected != actual:
                        self.report({'WARNING'}, 'Selection changed; refresh the object list before renaming')
                        return {'CANCELLED'}
                error = rename_selected(source, self.base_name, self.prefix, self.suffix,
                                        self.start_number, self.number_single,
                                        self.number_position, SEPARATORS[self.separator], objects=objects)
            if error:
                self.report({'WARNING'}, error)
                return {'CANCELLED'}
            floating.cancel_window(self, context)
            return {'FINISHED'}
        except ValueError as error:
            self.report({'WARNING'}, str(error))
            return {'CANCELLED'}


CLASSES = (BLENDERTOOLBAR_RENAMER_PG_entry, BLENDERTOOLBAR_RENAMER_UL_objects,
           BLENDERTOOLBAR_RENAMER_OT_refresh, BLENDERTOOLBAR_RENAMER_OT_rename_selected)
