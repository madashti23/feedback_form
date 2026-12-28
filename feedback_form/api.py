import frappe
from frappe import _
from frappe.utils import validate_email_address


@frappe.whitelist(allow_guest=True)
def submit_feedback(visitor_name: str, message: str, email: str | None = None) -> dict:
	"""Save a feedback form submission."""
	if not visitor_name or not visitor_name.strip():
		frappe.throw(_("Name is required."))
	if not message or not message.strip():
		frappe.throw(_("Message is required."))
	if email:
		validate_email_address(email.strip(), throw=True)

	doc = frappe.get_doc(
		{
			"doctype": "Feedback Entry",
			"visitor_name": visitor_name.strip()[:140],
			"email": (email or "").strip(),
			"message": message.strip()[:5000],
			"page_url": (frappe.local.request.headers.get("Referer") or "")[:500]
			if frappe.local.request
			else "",
		}
	)
	doc.insert()
	return {"name": doc.name}
