# Tevind Workforce Configuration

## Purpose

Stores the canonical graph configuration for Tevind Workforce as a single source of truth.

## Data spec

- **Schema version:** `schema_version`
- **Graph structure:** `graph_json` (neutral structure graph)
- **Graph layout:** `layout_json` (positions and layout)
- **DocType kind:** Single (`issingle = 1`)
- **Relations:** none

## Function surface

- `read_object_by_name_endpoint`
- `get_record_count_endpoint`
- `get_doctype_fields_endpoint`
- See `_editable/functions.py` and `_editable/function_registry.py`

## Rule boundaries

- Keep standard read/introspection endpoints unless extending intentionally.
- Keep `track_changes` enabled.
