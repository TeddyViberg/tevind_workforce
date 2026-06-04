# Copyright (c) 2026, Tevind AB and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from ._editable.function_registry import get_function_metadata
from ._editable.functions import get_doctype_fields, get_record_count, read_object_by_name


class WorkEntry(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		end_time: DF.Datetime | None
		motivation_level: DF.Literal["Self-forcing", "Mid", "Motivated", "Excited"] | None
		self_evaluation: DF.Text | None
		start_time: DF.Datetime
		todays_goals: DF.Text | None
		tokens_used: DF.Int
		user_work_contract: DF.Link
		work_location: DF.Literal["IN HOUSE", "DEPLOYED", "REMOTE"]
		work_satisfaction: DF.Literal["Unsatisfied", "Neutral", "Satisfied"] | None
	# end: auto-generated types

	pass


@frappe.whitelist()
def read_object_by_name_endpoint(name: str) -> dict:
	"""Read one Work Entry record by name."""
	return read_object_by_name("Work Entry", name)


@frappe.whitelist()
def get_record_count_endpoint() -> int:
	"""Return the number of Work Entry records."""
	return get_record_count("Work Entry")


@frappe.whitelist()
def get_doctype_fields_endpoint() -> list[dict]:
	"""Return field definitions for Work Entry."""
	return get_doctype_fields("Work Entry")


MCP_REACHABLE_ENDPOINTS = [
	"read_object_by_name_endpoint",
	"get_record_count_endpoint",
	"get_doctype_fields_endpoint",
]


def get_available_functions() -> list[dict]:
	"""MCP-friendly function metadata for this doctype."""
	allowed = set(MCP_REACHABLE_ENDPOINTS)
	return [item for item in get_function_metadata() if item.get("name") in allowed]
