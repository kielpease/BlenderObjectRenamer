"""Selected-object naming policy, independent of the UI and toolbar."""

from .naming import proposed_name

def selected_editable(context) -> list:
    """Return objects whose names can be changed in the source view layer."""
    return list(context.selected_editable_objects)


def ordered_selection(context) -> list:
    """Return selected editable objects active first, then alphabetically."""
    return sorted(selected_editable(context), key=lambda obj: (obj != context.active_object, obj.name))


def rename_selected(context, base_name: str, prefix: str = '', suffix: str = '',
                    start_number: int = 1, number_single: bool = False,
                    number_position: str = 'AFTER_SUFFIX', separator: str = '_',
                    *, objects=None) -> str | None:
    """Rename the editable selection, active first; return a user-facing failure."""
    if context.mode != 'OBJECT':
        return 'Switch the source editor to Object Mode before renaming'
    objects = ordered_selection(context) if objects is None else objects
    if not objects:
        return 'No editable objects are selected'
    try:
        names = [proposed_name(base_name, prefix, suffix, start_number, index,
                               len(objects), number_single, number_position, separator)
                 for index in range(len(objects))]
    except ValueError as error:
        return str(error)
    for obj, name in zip(objects, names):
        obj.name = name
    return None
