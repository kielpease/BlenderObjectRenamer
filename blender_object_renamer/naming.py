"""Pure naming format used by the preview and execution policy."""


def proposed_name(base_name: str, prefix: str, suffix: str, start_number: int,
                  index: int, count: int, number_single: bool = False,
                  number_position: str = 'AFTER_SUFFIX', separator: str = '_') -> str:
    """Format literal affixes around the base and optional three-digit counter."""
    base = base_name.strip()
    if not base:
        raise ValueError('Enter a non-empty base name')
    if not 0 <= start_number <= 1000000000:
        raise ValueError('Starting number must be between 0 and 1,000,000,000')
    if number_position not in {'BEFORE_SUFFIX', 'AFTER_SUFFIX'}:
        raise ValueError('Choose numbering before or after the suffix')
    if separator not in {'.', '_', ''}:
        raise ValueError('Choose a dot, underscore or no number separator')
    number = f'{separator}{start_number + index:03}' if count > 1 or number_single else ''
    if number_position == 'BEFORE_SUFFIX':
        return f'{prefix}{base}{number}{suffix}'
    return f'{prefix}{base}{suffix}{number}'
