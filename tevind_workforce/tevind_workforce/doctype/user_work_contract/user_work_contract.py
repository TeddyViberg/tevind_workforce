# Copyright (c) 2026, Tevind AB and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document

from ._editable.function_registry import get_function_metadata
from ._editable.functions import get_doctype_fields, get_record_count, read_object_by_name


class UserWorkContract(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		contract_type: DF.Literal["MONTHLY", "HOURLY", "TOKEN"]
		currency: DF.Link
		status: DF.Literal["DRAFT", "PENDING_SIGNATURE", "ACTIVE", "EXPIRED", "CANCELLED"]
		hourly_salary: DF.Currency
		monthly_salary: DF.Currency
		price_per_token: DF.Currency
		remarks: DF.SmallText | None
		user: DF.Link
		workforce_entity: DF.Link
	# end: auto-generated types

	pass


@frappe.whitelist()
def read_object_by_name_endpoint(name: str) -> dict:
	"""Read one User Work Contract record by name."""
	return read_object_by_name("User Work Contract", name)


@frappe.whitelist()
def get_record_count_endpoint() -> int:
	"""Return the number of User Work Contract records."""
	return get_record_count("User Work Contract")


@frappe.whitelist()
def get_doctype_fields_endpoint() -> list[dict]:
	"""Return field definitions for User Work Contract."""
	return get_doctype_fields("User Work Contract")


MCP_REACHABLE_ENDPOINTS = [
	"read_object_by_name_endpoint",
	"get_record_count_endpoint",
	"get_doctype_fields_endpoint",
]


def get_available_functions() -> list[dict]:
	"""MCP-friendly function metadata for this doctype."""
	allowed = set(MCP_REACHABLE_ENDPOINTS)
	return [item for item in get_function_metadata() if item.get("name") in allowed]
