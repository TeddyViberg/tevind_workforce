// Copyright (c) 2026, Tevind AB and contributors
// For license information, please see license.txt

frappe.ui.form.on("User Work Contract", {
	refresh(frm) {
		frm.trigger("contract_type");
	},
	contract_type(frm) {
		const contract_type = frm.doc.contract_type;
		frm.toggle_display("monthly_salary", contract_type === "MONTHLY");
		frm.toggle_display("hourly_salary", contract_type === "HOURLY");
		frm.toggle_display("price_per_token", contract_type === "TOKEN");
	},
});
