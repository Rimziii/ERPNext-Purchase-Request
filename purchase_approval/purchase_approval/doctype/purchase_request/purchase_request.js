frappe.ui.form.on("Purchase Request", {
	refresh(frm) {
		if (frm.doc.workflow_state === "Rejected") {
			frm.dashboard.set_headline_alert(__("This request was rejected"), "red");
		}
	},

	// Fires when a row is deleted from the items table
	items_remove(frm) {
		calculate_total(frm);
	},
});

frappe.ui.form.on("Purchase Request Item", {
	quantity(frm, cdt, cdn) {
		calculate_row(frm, cdt, cdn);
	},

	rate(frm, cdt, cdn) {
		calculate_row(frm, cdt, cdn);
	},
});

function calculate_row(frm, cdt, cdn) {
	const row = locals[cdt][cdn];
	frappe.model.set_value(cdt, cdn, "amount", flt(row.quantity) * flt(row.rate));
	calculate_total(frm);
}

function calculate_total(frm) {
	let total = 0;
	(frm.doc.items || []).forEach((row) => {
		total += flt(row.amount);
	});
	frm.set_value("total_amount", total);
}
