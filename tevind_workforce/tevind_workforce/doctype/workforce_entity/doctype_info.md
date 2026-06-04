# Workforce Entity

## Purpose

Stores a workforce party (person or organisation) used across Tevind Workforce: legal identity, domicile, contact details, and free-form notes.

## Data spec

- **Identity:** `entity_name`, `identification_number` (org. no. or personal identity number)
- **Legal domicile:** `legal_address`, `legal_country` (Link to Frappe `Country`)
- **Contact:** `phone`, `email`
- **Free text:** `notes` (longer text), `remarks` (short notes)
- **Relations:** one Link field (`legal_country` → `Country`); no other node links

## Function surface

- Standard exposed endpoints:
  - `read_object_by_name_endpoint`
  - `get_record_count_endpoint`
  - `get_doctype_fields_endpoint`
- Implementation: `_editable/functions.py`
- MCP exposure: `MCP_REACHABLE_ENDPOINTS` in `workforce_entity.py`
- Metadata: `_editable/function_registry.py`

## Ownership and boundaries

### Editable by implementer

- Field definitions in `workforce_entity.json`
- Function code in `_editable/functions.py`
- `MCP_REACHABLE_ENDPOINTS` and registry metadata when adding endpoints

### Do not touch unless template spec change is intentional

- `_do_not_touch_template_spec` folder

## Rule boundaries

- Keep at most one Link/reference doctype field (currently `legal_country`).
- Keep the three standard read/introspection endpoints unless intentionally extending.
- Keep `track_changes` enabled.

## Function extension guide

See the DatNode template `doctype_info.md` in `Data_storage_Node/Template/` for the standard workflow (implement → whitelist wrapper → `MCP_REACHABLE_ENDPOINTS` → registry → validator).
