"""Selected-object naming policy, independent of the UI and toolbar."""


def selected_editable(context) -> list:
    """Return objects whose names can be changed in the source view layer."""
    return list(context.selected_editable_objects)


def rename_selected(context, base_name: str) -> str | None:
    """Rename the editable selection, active first; return a user-facing failure."""
    name = base_name.strip()
    if not name:
        return 'Enter a non-empty name'
    objects = selected_editable(context)
    if not objects:
        return 'No editable objects are selected'
    active = context.active_object
    objects.sort(key=lambda obj: (obj != active, obj.name))
    for index, obj in enumerate(objects, 1):
        obj.name = name if len(objects) == 1 else f'{name}_{index:03}'
    return None
