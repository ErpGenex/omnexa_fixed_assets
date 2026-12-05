# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe import _
from frappe.utils import cint, getdate, nowdate

from omnexa_core.omnexa_core.utils.report_charts import auto_chart_for_columns
from omnexa_fixed_assets.utils.report_filters import merge_navbar_report_filters


def execute(filters=None):
	filters = merge_navbar_report_filters(filters)
	horizon = cint(filters.get("horizon_days")) or 180

	conditions = [
		"ip.docstatus < 2",
		"ip.end_date IS NOT NULL",
		"ip.end_date >= CURDATE()",
		"ip.end_date <= DATE_ADD(CURDATE(), INTERVAL %(horizon)s DAY)",
	]
	values = {"horizon": horizon}
	if filters.get("company"):
		conditions.append("ip.company = %(company)s")
		values["company"] = filters.company
	if filters.get("branch"):
		conditions.append("ip.branch = %(branch)s")
		values["branch"] = filters.branch

	data = frappe.db.sql(
		f"""
		select
			ip.name,
			ip.company,
			ip.branch,
			ip.insurance_company,
			ip.coverage_type,
			ip.fixed_asset,
			ip.policy_number,
			ip.end_date,
			DATEDIFF(ip.end_date, CURDATE()) as days_to_expiry,
			ip.annual_premium,
			ip.policy_status
		from `tabInsurance Policy` ip
		where {' and '.join(conditions)}
		order by ip.end_date asc
		""",
		values,
		as_dict=True,
	)

	columns = [
		{"label": _("Policy"), "fieldname": "name", "fieldtype": "Link", "options": "Insurance Policy", "width": 160},
		{"label": _("Company"), "fieldname": "company", "fieldtype": "Link", "options": "Company", "width": 120},
		{"label": _("Branch"), "fieldname": "branch", "fieldtype": "Link", "options": "Branch", "width": 120},
		{"label": _("Insurer"), "fieldname": "insurance_company", "fieldtype": "Link", "options": "Insurance Company", "width": 160},
		{"label": _("Coverage"), "fieldname": "coverage_type", "fieldtype": "Link", "options": "Insurance Coverage Type", "width": 150},
		{"label": _("Asset"), "fieldname": "fixed_asset", "fieldtype": "Link", "options": "Fixed Asset", "width": 140},
		{"label": _("Policy #"), "fieldname": "policy_number", "fieldtype": "Data", "width": 110},
		{"label": _("Expiry Date"), "fieldname": "end_date", "fieldtype": "Date", "width": 110},
		{"label": _("Days to Expiry"), "fieldname": "days_to_expiry", "fieldtype": "Int", "width": 110},
		{"label": _("Annual Premium"), "fieldname": "annual_premium", "fieldtype": "Currency", "width": 130},
		{"label": _("Status"), "fieldname": "policy_status", "fieldtype": "Data", "width": 110},
	]
	chart = auto_chart_for_columns(data, columns)
	return columns, data, None, chart
