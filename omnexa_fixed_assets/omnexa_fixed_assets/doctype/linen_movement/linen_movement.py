# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe.model.document import Document

from omnexa_fixed_assets.utils.hotel_guard import enforce_hotel_feature_enabled
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class LinenMovement(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="LINEN-", digits=5)
	def validate(self):
		enforce_hotel_feature_enabled()
