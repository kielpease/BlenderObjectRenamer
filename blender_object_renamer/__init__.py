"""Blender Object Renamer: independently installable development add-on."""

bl_info = {
    'name': 'Blender Object Renamer',
    'description': 'Independent floating tool; BlenderToolbar is optional',
    'version': (0, 1, 17),
    'blender': (5, 2, 0),
    'category': 'Interface',
    'warning': 'Development prototype',
}


def register():
    from . import registration
    registration.register()


def unregister():
    from . import registration
    registration.unregister()
