import frappe
from frappe import _
from frappe.model.document import Document
from frappe.utils import flt

# Requests above this total must have a reason
APPROVAL_LIMIT = 100000


class PurchaseRequest(Document):
	def validate(self):
		self.validate_items()
		self.calculate_totals()
		self.validate_limit()

	def validate_items(self):
		if not self.items:
			frappe.throw(_("Add at least one item."))

		for row in self.items:
			if flt(row.quantity) <= 0:
				frappe.throw(_("Row {0}: Quantity must be greater than 0.").format(row.idx))
			if flt(row.rate) <= 0:
				frappe.throw(_("Row {0}: Rate must be greater than 0.").format(row.idx))

	def calculate_totals(self):
		total = 0
		for row in self.items:
			row.amount = flt(row.quantity) * flt(row.rate)
			total += row.amount
		self.total_amount = total

	def validate_limit(self):
		if self.total_amount > APPROVAL_LIMIT and not self.reason:
			frappe.throw(_("Total is above {0}. Please add a reason.").format(APPROVAL_LIMIT))


@frappe.whitelist(methods=["GET"])
def get_pending_requests():
	"""Return all purchase requests that are waiting for approval.

	Uses get_list, so each user only sees what their permissions allow.
	"""
	return frappe.get_list(
		"Purchase Request",
		filters={"workflow_state": "Pending Approval"},
		fields=["name", "requester", "department", "total_amount", "request_date"],
		order_by="request_date desc",
	)
