"""Rebrand source and labels in bundled upstream resources."""

import os
import re
from pathlib import Path

_PRODUCT = re.compile('helium', re.IGNORECASE)
_NAMES = {'helium': 'gallium', 'Helium': 'Gallium', 'HELIUM': 'GALLIUM'}
_UPSTREAM_REFERENCE = re.compile(
    r'((?:https?|git)://[^\s"\'<>]+'
    r'|@imput/helium-prism\b|\bHeliumLogo\b'
    r'|assets/helium/|helium-(?:annoyances|unbreak)\b)')
_SOURCE_TYPES = {'.gn', '.grdp', '.html', '.in', '.js', '.json', '.mts',
                 '.svelte', '.ts', '.yaml', '.yml'}


def _replace_product(text):
    return _PRODUCT.sub(lambda match: _NAMES.get(match.group(), 'Gallium'), text)


def _rebrand_file(path):
    original = path.read_text(encoding='utf-8')
    lines = []
    for line in original.splitlines(keepends=True):
        if 'copyright' in line.lower():
            lines.append(line)
            continue
        chunks = _UPSTREAM_REFERENCE.split(line)
        chunks[::2] = map(_replace_product, chunks[::2])
        lines.append(''.join(chunks))
    updated = ''.join(lines)
    if updated != original:
        path.write_text(updated, encoding='utf-8')


def rebrand_onboarding(root):
    """Keep packaged build inputs, generated resource names, and IPC in sync."""
    for folder, subfolders, files in os.walk(root):
        subfolders[:] = [name for name in subfolders if name != 'node_modules']
        for name in files:
            path = Path(folder) / name
            if path.suffix not in _SOURCE_TYPES or path.is_symlink():
                continue
            _rebrand_file(path)
            renamed = path.with_name(_replace_product(path.name))
            if renamed != path:
                path.replace(renamed)


def rebrand_ublock(root):
    """Update the embedded fork's labels while retaining upstream filter IDs."""
    for name in ('assets/assets.json', 'about.html', 'js/about.js', 'js/storage.js'):
        _rebrand_file(root / name)
