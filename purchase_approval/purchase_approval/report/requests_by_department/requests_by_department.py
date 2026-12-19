import frappe
from frappe import _


def execute(filters=None):
	return get_columns(), get_data(filters)


def get_columns():
	return [
		{
			"label": _("Department"),
			"fieldname": "department",
			"fieldtype": "Link",
			"options": "Department",
			"width": 200,
		},
		{"label": _("Status"), "fieldname": "workflow_state", "fieldtype": "Data", "width": 140},
		{"label": _("Requests"), "fieldname": "request_count", "fieldtype": "Int", "width": 100},
		{"label": _("Total Amount"), "fieldname": "total_amount", "fieldtype": "Currency", "width": 140},
	]


def get_data(filters):
	conditions = ""
	values = {}

	if filters and filters.get("department"):
		conditions = " AND department = %(department)s"
		values["department"] = filters["department"]

	return frappe.db.sql(
		f"""
		SELECT
			department,
			workflow_state,
			COUNT(name) AS request_count,
			SUM(total_amount) AS total_amount
		FROM `tabPurchase Request`
		WHERE 1 = 1 {conditions}
		GROUP BY department, workflow_state
		ORDER BY department, workflow_state
		""",
		values,
		as_dict=True,
	)
