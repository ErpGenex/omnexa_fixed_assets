# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe import _

from omnexa_core.omnexa_core.utils.report_charts import auto_chart_for_columns
from omnexa_fixed_assets.utils.report_filters import merge_navbar_report_filters


def execute(filters=None):
	filters = merge_navbar_report_filters(filters)

	conditions = ["ic.docstatus < 2"]
	values = {}
	if filters.get("company"):
		conditions.append("ic.company = %(company)s")
		values["company"] = filters.company
	if filters.get("branch"):
		conditions.append("ic.branch = %(branch)s")
		values["branch"] = filters.branch
	if filters.get("from_date"):
		conditions.append("ic.claim_date >= %(from_date)s")
		values["from_date"] = filters.from_date
	if filters.get("to_date"):
		conditions.append("ic.claim_date <= %(to_date)s")
		values["to_date"] = filters.to_date

	data = frappe.db.sql(
		f"""
		select
			ic.name,
			ic.company,
			ic.branch,
			ic.insurance_policy,
			ic.claim_date,
			ic.claim_status,
			ic.claim_amount,
			DATEDIFF(CURDATE(), ic.claim_date) as claim_age_days
		from `tabInsurance Claim` ic
		where {' and '.join(conditions)}
		order by ic.claim_date desc
		""",
		values,
		as_dict=True,
	)

	summary = frappe.db.sql(
		f"""
		select
			ic.claim_status,
			count(*) as claim_count,
			sum(ic.claim_amount) as total_amount,
			avg(ic.claim_amount) as avg_amount,
			avg(DATEDIFF(CURDATE(), ic.claim_date)) as avg_age_days
		from `tabInsurance Claim` ic
		where {' and '.join(conditions)}
		group by ic.claim_status
		""",
		values,
		as_dict=True,
	)

	columns = [
		{"label": _("Claim"), "fieldname": "name", "fieldtype": "Link", "options": "Insurance Claim", "width": 160},
		{"label": _("Company"), "fieldname": "company", "fieldtype": "Link", "options": "Company", "width": 120},
		{"label": _("Branch"), "fieldname": "branch", "fieldtype": "Link", "options": "Branch", "width": 120},
		{"label": _("Policy"), "fieldname": "insurance_policy", "fieldtype": "Link", "options": "Insurance Policy", "width": 160},
		{"label": _("Claim Date"), "fieldname": "claim_date", "fieldtype": "Date", "width": 110},
		{"label": _("Status"), "fieldname": "claim_status", "fieldtype": "Data", "width": 120},
		{"label": _("Amount"), "fieldname": "claim_amount", "fieldtype": "Currency", "width": 130},
		{"label": _("Age (days)"), "fieldname": "claim_age_days", "fieldtype": "Int", "width": 100},
	]
	chart = auto_chart_for_columns(data, columns)
	return columns, data, None, chart, summary
