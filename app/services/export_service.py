"""Order export file generation and retrieval service."""

import os

EXPORT_DIR = os.path.abspath(
    os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "exports")
)


def write_exported_file(filename: str, content: str) -> str:
    """Write export content to a file inside the export directory."""
    os.makedirs(EXPORT_DIR, exist_ok=True)
    base_dir = os.path.realpath(EXPORT_DIR)
    target_path = os.path.realpath(os.path.join(base_dir, filename))
    if os.path.commonpath([base_dir, target_path]) != base_dir or target_path == base_dir:
        raise ValueError("Invalid export filename.")
    with open(target_path, "w", encoding="utf-8") as handle:
        handle.write(content)
    return target_path


def read_exported_file(filename: str) -> str:
    """Read and return the contents of an exported file."""
    base_dir = os.path.realpath(EXPORT_DIR)
    target_path = os.path.realpath(os.path.join(base_dir, filename))
    if os.path.commonpath([base_dir, target_path]) != base_dir or target_path == base_dir:
        raise ValueError("Invalid export filename.")
    with open(target_path, "r", encoding="utf-8") as handle:
        return handle.read()
