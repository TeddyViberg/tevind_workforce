# Work Entry

## Purpose

Records a work session tied to a **User Work Contract**: time range, location, token usage, and end-of-day reflection.

## Data spec

- **Relation (required):** `user_work_contract` → User Work Contract
- **Time:** `start_time`, `end_time`; `tokens_used` (non-negative int, default 0)
- **Location:** `work_location` — `IN HOUSE` | `DEPLOYED` | `REMOTE`
- **Reflection:** `motivation_level`, `todays_goals`, `work_satisfaction`, `self_evaluation`
- **Link policy:** single DatNode link (`user_work_contract`)

## Function surface

- `read_object_by_name_endpoint`, `get_record_count_endpoint`, `get_doctype_fields_endpoint`
- See `_editable/functions.py`, `MCP_REACHABLE_ENDPOINTS`, `_editable/function_registry.py`

## Rule boundaries

- Required link: `user_work_contract`
- Keep standard read/introspection endpoints unless extending intentionally
- Keep `track_changes` enabled
