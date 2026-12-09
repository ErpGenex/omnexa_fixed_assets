# Copyright (c) 2026, Omnexa and contributors
# License: See license.txt

from frappe.model.document import Document
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class AssetReliabilityTrend(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="ART-", digits=5)
	pass
