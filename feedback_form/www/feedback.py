import frappe
from frappe import _
from frappe.sessions import get_csrf_token


def get_context(context):
	settings = frappe.get_single("Feedback Form Settings")
	if not settings.enable_feedback_page:
		frappe.local.flags.redirect_location = "/"
		raise frappe.Redirect

	context.no_cache = 1
	context.heading = settings.page_heading or _("Share your feedback")
	context.intro = settings.page_intro or _("Tell us what you think.")
	context.success_message = settings.success_message or _("Thank you for your feedback.")
	context.csrf_token = get_csrf_token()
	return context
