# Copyright (c) 2026, Tevind AB and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from ._editable.function_registry import get_function_metadata
from ._editable.functions import get_doctype_fields, get_record_count, read_object_by_name


class TevindWorkforceSpecificationRequest(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		business_requirement: DF.Text
		priority: DF.Literal["Critical", "High", "Medium", "Low", "Nice to Have"]
		request_title: DF.Data
		status: DF.Literal["Draft", "Requested", "Confirmed", "Implemented", "Discarded"]
		technical_interpretation: DF.Text | None
	# end: auto-generated types

	pass


@frappe.whitelist()
def read_object_by_name_endpoint(name: str) -> dict:
	"""Read one specification request record by name."""
	return read_object_by_name("Tevind Workforce Specification Request", name)


@frappe.whitelist()
def get_record_count_endpoint() -> int:
	"""Return the number of specification request records."""
	return get_record_count("Tevind Workforce Specification Request")


@frappe.whitelist()
def get_doctype_fields_endpoint() -> list[dict]:
	"""Return field definitions for this doctype."""
	return get_doctype_fields("Tevind Workforce Specification Request")


MCP_REACHABLE_ENDPOINTS = [
	"read_object_by_name_endpoint",
	"get_record_count_endpoint",
	"get_doctype_fields_endpoint",
]


def get_available_functions() -> list[dict]:
	"""MCP-friendly function metadata for this doctype."""
	allowed = set(MCP_REACHABLE_ENDPOINTS)
	return [item for item in get_function_metadata() if item.get("name") in allowed]
