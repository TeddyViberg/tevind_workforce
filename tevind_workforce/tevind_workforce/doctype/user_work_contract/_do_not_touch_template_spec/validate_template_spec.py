"""Self-contained validator for User Work Contract (DatNode + relation extensions).

Run:
    python _do_not_touch_template_spec/validate_template_spec.py
"""

from __future__ import annotations

import ast
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
JSON_FILE = ROOT / "user_work_contract.json"
DOCTYPE_PY_FILE = ROOT / "user_work_contract.py"
FUNCTION_REGISTRY_FILE = ROOT / "_editable" / "function_registry.py"
FUNCTION_IMPL_FILE = ROOT / "_editable" / "functions.py"
INFO_FILE = ROOT / "doctype_info.md"

REQUIRED_STANDARD_ENDPOINTS = [
	"read_object_by_name_endpoint",
	"get_record_count_endpoint",
	"get_doctype_fields_endpoint",
]

ALLOWED_LINK_OPTIONS = {"Workforce Entity", "User", "Currency"}


def _validate_json_spec(errors: list[str]) -> None:
	if not JSON_FILE.exists():
		errors.append("Missing doctype json file: user_work_contract.json")
		return
	data = json.loads(JSON_FILE.read_text(encoding="utf-8"))
	if data.get("track_changes") != 1:
		errors.append("`track_changes` must be set to 1.")

	link_fields = [f for f in data.get("fields", []) if f.get("fieldtype") == "Link"]
	link_by_name = {f.get("fieldname"): f for f in link_fields}

	for fieldname in ("workforce_entity", "user"):
		field = link_by_name.get(fieldname)
		if not field or not field.get("reqd"):
			errors.append(f"Required Link field `{fieldname}` must exist and be mandatory.")

	for field in link_fields:
		options = field.get("options")
		if options not in ALLOWED_LINK_OPTIONS:
			errors.append(
				f"Link field `{field.get('fieldname')}` has disallowed options `{options!r}`."
			)

	non_user_links = [f for f in link_fields if f.get("options") != "User"]
	if len(non_user_links) > 2:
		errors.append(
			"At most two non-User Link fields are allowed (Workforce Entity + Currency)."
		)


def _validate_required_files(errors: list[str]) -> None:
	for required in (
		DOCTYPE_PY_FILE,
		FUNCTION_REGISTRY_FILE,
		FUNCTION_IMPL_FILE,
		INFO_FILE,
	):
		if not required.exists():
			errors.append(f"Missing required file: {required.relative_to(ROOT)}")


def _extract_mcp_reachable_endpoints() -> list[str] | None:
	module = ast.parse(DOCTYPE_PY_FILE.read_text(encoding="utf-8"))
	for node in module.body:
		if isinstance(node, ast.Assign):
			for target in node.targets:
				if isinstance(target, ast.Name) and target.id == "MCP_REACHABLE_ENDPOINTS":
					value = ast.literal_eval(node.value)
					if isinstance(value, list) and all(isinstance(x, str) for x in value):
						return value
	return None


def _extract_function_metadata() -> list[dict] | None:
	module = ast.parse(FUNCTION_REGISTRY_FILE.read_text(encoding="utf-8"))
	for node in module.body:
		if isinstance(node, ast.FunctionDef) and node.name == "get_function_metadata":
			for child in node.body:
				if isinstance(child, ast.Return):
					value = ast.literal_eval(child.value)
					if isinstance(value, list) and all(isinstance(x, dict) for x in value):
						return value
	return None


def _validate_function_surface(errors: list[str]) -> None:
	if not DOCTYPE_PY_FILE.exists() or not FUNCTION_REGISTRY_FILE.exists():
		return

	endpoints = _extract_mcp_reachable_endpoints()
	if endpoints is None:
		errors.append("`MCP_REACHABLE_ENDPOINTS` must exist and be a literal list[str].")
		return

	if endpoints != REQUIRED_STANDARD_ENDPOINTS:
		errors.append(
			"Default template spec requires `MCP_REACHABLE_ENDPOINTS` to be exactly "
			f"{REQUIRED_STANDARD_ENDPOINTS!r}."
		)

	metadata = _extract_function_metadata()
	if metadata is None:
		errors.append(
			"`get_function_metadata()` must return a literal list[dict] in function_registry.py."
		)
		return

	metadata_by_name = {
		item.get("name"): item for item in metadata if isinstance(item.get("name"), str)
	}
	for endpoint in endpoints:
		if endpoint not in metadata_by_name:
			errors.append(f"MCP endpoint `{endpoint}` is missing metadata in function_registry.py.")

	for endpoint in REQUIRED_STANDARD_ENDPOINTS:
		endpoint_meta = metadata_by_name.get(endpoint)
		if not endpoint_meta:
			continue
		if endpoint_meta.get("crud_action") != "read":
			errors.append(f"Standard endpoint `{endpoint}` metadata must set `crud_action` to `read`.")
		if endpoint_meta.get("required_scope") != "doctype:read":
			errors.append(
				f"Standard endpoint `{endpoint}` metadata must set `required_scope` to `doctype:read`."
			)


def main() -> int:
	errors: list[str] = []
	_validate_json_spec(errors)
	_validate_required_files(errors)
	_validate_function_surface(errors)

	if errors:
		print("DatNode template spec validation failed:")
		for err in errors:
			print(f"- {err}")
		return 1

	print("DatNode template spec validation passed.")
	return 0


if __name__ == "__main__":
	raise SystemExit(main())
