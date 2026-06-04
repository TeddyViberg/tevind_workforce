"""MCP-oriented metadata for Specification Request external functions."""


def get_function_metadata() -> list[dict]:
	"""Return MCP-compatible metadata for all defined functions."""
	return [
		{
			"name": "read_object_by_name_endpoint",
			"crud_action": "read",
			"title": "Read object by name",
			"description": "Read one specification request by its unique name/id.",
			"safe_for_external_access": True,
			"required_scope": "doctype:read",
			"idempotent": True,
			"input_schema": {
				"type": "object",
				"properties": {
					"name": {
						"type": "string",
						"description": "Unique record name/id in the DocType table.",
					}
				},
				"required": ["name"],
				"additionalProperties": False,
			},
			"output_schema": {
				"type": "object",
				"description": "Frappe document as dict.",
			},
			"authz": {
				"policy_file": "tevind_workforce_specification_request.py::MCP_REACHABLE_ENDPOINTS",
				"enforced_by": "caller integration layer or API gateway",
			},
		},
		{
			"name": "get_record_count_endpoint",
			"crud_action": "read",
			"title": "Get record count",
			"description": "Return the total number of specification request records.",
			"safe_for_external_access": True,
			"required_scope": "doctype:read",
			"idempotent": True,
			"input_schema": {
				"type": "object",
				"properties": {},
				"additionalProperties": False,
			},
			"output_schema": {
				"type": "integer",
				"description": "Total record count.",
			},
			"authz": {
				"policy_file": "tevind_workforce_specification_request.py::MCP_REACHABLE_ENDPOINTS",
				"enforced_by": "caller integration layer or API gateway",
			},
		},
		{
			"name": "get_doctype_fields_endpoint",
			"crud_action": "read",
			"title": "Get DocType fields",
			"description": "Return field definitions for the specification request doctype.",
			"safe_for_external_access": True,
			"required_scope": "doctype:read",
			"idempotent": True,
			"input_schema": {
				"type": "object",
				"properties": {},
				"additionalProperties": False,
			},
			"output_schema": {
				"type": "array",
				"description": "List of field definition objects.",
				"items": {
					"type": "object",
					"properties": {
						"fieldname": {"type": "string"},
						"fieldtype": {"type": "string"},
						"label": {"type": "string"},
						"options": {"type": ["string", "null"]},
						"reqd": {"type": "boolean"},
						"in_list_view": {"type": "boolean"},
					},
				},
			},
			"authz": {
				"policy_file": "tevind_workforce_specification_request.py::MCP_REACHABLE_ENDPOINTS",
				"enforced_by": "caller integration layer or API gateway",
			},
		},
	]
