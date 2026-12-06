"""Generate random names, short text snippets, and simple data samples."""

__version__ = "0.1.0"

from randcontent.generate import (
    generate_names,
    generate_records,
    generate_text,
    records_to_csv,
    records_to_json,
)

__all__ = [
    "__version__",
    "generate_names",
    "generate_records",
    "generate_text",
    "records_to_csv",
    "records_to_json",
]
