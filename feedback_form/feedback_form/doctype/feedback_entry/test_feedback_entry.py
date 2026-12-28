import frappe
from frappe.tests.utils import FrappeTestCase


class TestFeedbackEntry(FrappeTestCase):
	def test_create_feedback_entry(self):
		doc = frappe.get_doc(
			{
				"doctype": "Feedback Entry",
				"visitor_name": "Test Visitor",
				"email": "visitor@example.com",
				"message": "Test message",
			}
		).insert()
		self.assertEqual(doc.visitor_name, "Test Visitor")
