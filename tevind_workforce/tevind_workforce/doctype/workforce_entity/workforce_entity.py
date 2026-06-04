# Copyright (c) 2026, Tevind AB and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from ._editable.function_registry import get_function_metadata
from ._editable.functions import get_doctype_fields, get_record_count, read_object_by_name


class WorkforceEntity(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		email: DF.Data | None
		entity_name: DF.Data
		identification_number: DF.Data | None
		legal_address: DF.SmallText | None
		legal_country: DF.Link | None
		notes: DF.Text | None
		phone: DF.Phone | None
		remarks: DF.SmallText | None
	# end: auto-generated types

	pass


@frappe.whitelist()
def read_object_by_name_endpoint(name: str) -> dict:
	"""Read one Workforce Entity record by name."""
	return read_object_by_name("Workforce Entity", name)


@frappe.whitelist()
def get_record_count_endpoint() -> int:
	"""Return the number of Workforce Entity records."""
	return get_record_count("Workforce Entity")


@frappe.whitelist()
def get_doctype_fields_endpoint() -> list[dict]:
	"""Return field definitions for Workforce Entity."""
	return get_doctype_fields("Workforce Entity")


MCP_REACHABLE_ENDPOINTS = [
	"read_object_by_name_endpoint",
	"get_record_count_endpoint",
	"get_doctype_fields_endpoint",
]


def get_available_functions() -> list[dict]:
	"""MCP-friendly function metadata for this doctype."""
	allowed = set(MCP_REACHABLE_ENDPOINTS)
	return [item for item in get_function_metadata() if item.get("name") in allowed]
