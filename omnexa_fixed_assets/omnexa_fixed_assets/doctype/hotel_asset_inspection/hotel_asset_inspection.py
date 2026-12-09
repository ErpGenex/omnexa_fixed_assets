# Copyright (c) 2026, Omnexa and contributors
# License: See license.txt

import frappe
from frappe import _
from frappe.model.document import Document

from omnexa_fixed_assets.utils.hotel_field_defaults import sync_hotel_fields_from_fixed_asset
from omnexa_fixed_assets.utils.hotel_guard import enforce_hotel_feature_enabled
from omnexa_accounting.utils.enterprise_codes import ensure_invoice_name


class HotelAssetInspection(Document):

	def autoname(self):
		ensure_invoice_name(self, prefix="HAI-", digits=5)
	def validate(self):
		enforce_hotel_feature_enabled()
		sync_hotel_fields_from_fixed_asset(self)
		asset = frappe.db.get_value("Fixed Asset", self.fixed_asset, ["company", "branch"], as_dict=True)
		if not asset:
			frappe.throw(_("Fixed Asset does not exist."), title=_("Fixed Asset"))
		if asset.company != self.company:
			frappe.throw(_("Fixed Asset must belong to the same company."), title=_("Company"))
