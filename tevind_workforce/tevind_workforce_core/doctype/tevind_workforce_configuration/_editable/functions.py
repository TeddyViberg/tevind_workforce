"""Editable function implementations for Tevind Workforce Configuration."""

import frappe


def read_object_by_name(doctype_name: str, name: str) -> dict:
	"""Read one object by name/id."""
	doc = frappe.get_doc(doctype_name, name)
	return doc.as_dict()


def get_record_count(doctype_name: str) -> int:
	"""Return total number of records for this DocType."""
	return frappe.db.count(doctype_name)


def get_doctype_fields(doctype_name: str) -> list[dict]:
	"""Return field definitions for this DocType (for agents and tooling)."""
	meta = frappe.get_meta(doctype_name)
	return [
		{
			"fieldname": field.fieldname,
			"fieldtype": field.fieldtype,
			"label": field.label,
			"options": field.options or None,
			"reqd": bool(field.reqd),
			"in_list_view": bool(field.in_list_view),
		}
		for field in meta.fields
		if field.fieldname
	]
