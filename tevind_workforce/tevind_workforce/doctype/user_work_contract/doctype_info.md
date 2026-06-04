# User Work Contract

## Purpose

Links a Frappe `User` to a `Workforce Entity` with compensation terms for monthly employment, hourly work, or token-based (AI) billing.

## Data spec

- **Relations (required):** `workforce_entity` → Workforce Entity, `user` → User
- **Contract:** `contract_type` — `MONTHLY` | `HOURLY` | `TOKEN`; `status` — `DRAFT` | `PENDING_SIGNATURE` | `ACTIVE` | `EXPIRED` | `CANCELLED` (default `DRAFT`)
- **Currency:** `currency` → Frappe `Currency` (amount fields use `options: currency`)
- **Compensation (by type):** `monthly_salary`, `hourly_salary`, `price_per_token`
- **Notes:** `remarks`
- **Link policy:** one DatNode link (`workforce_entity`), `User` (spec exception), one Frappe-system link (`currency`)

## Function surface

- `read_object_by_name_endpoint`, `get_record_count_endpoint`, `get_doctype_fields_endpoint`
- See `_editable/functions.py`, `MCP_REACHABLE_ENDPOINTS`, `_editable/function_registry.py`

## Rule boundaries

- Required links: `workforce_entity`, `user`
- Keep standard read/introspection endpoints unless extending intentionally
- Keep `track_changes` enabled
