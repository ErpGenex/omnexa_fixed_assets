# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe import _

from omnexa_core.omnexa_core.utils.report_charts import auto_chart_for_columns
from omnexa_fixed_assets.utils.report_filters import merge_navbar_report_filters


def execute(filters=None):
	filters = merge_navbar_report_filters(filters)

	conditions = ["ip.docstatus < 2", "ip.end_date >= CURDATE()"]
	values = {}
	if filters.get("company"):
		conditions.append("ip.company = %(company)s")
		values["company"] = filters.company
	if filters.get("branch"):
		conditions.append("ip.branch = %(branch)s")
		values["branch"] = filters.branch

	data = frappe.db.sql(
		f"""
		select
			ip.branch,
			ip.insurance_company,
			ip.coverage_type,
			ip.policy_status,
			count(*) as policy_count,
			sum(ip.annual_premium) as total_premium,
			sum(ip.annual_premium) / count(*) as avg_premium
		from `tabInsurance Policy` ip
		where {' and '.join(conditions)}
		group by ip.branch, ip.insurance_company, ip.coverage_type, ip.policy_status
		order by total_premium desc
		""",
		values,
		as_dict=True,
	)

	columns = [
		{"label": _("Branch"), "fieldname": "branch", "fieldtype": "Link", "options": "Branch", "width": 130},
		{"label": _("Insurer"), "fieldname": "insurance_company", "fieldtype": "Link", "options": "Insurance Company", "width": 170},
		{"label": _("Coverage"), "fieldname": "coverage_type", "fieldtype": "Link", "options": "Insurance Coverage Type", "width": 160},
		{"label": _("Status"), "fieldname": "policy_status", "fieldtype": "Data", "width": 110},
		{"label": _("Policies"), "fieldname": "policy_count", "fieldtype": "Int", "width": 90},
		{"label": _("Total Premium"), "fieldname": "total_premium", "fieldtype": "Currency", "width": 140},
		{"label": _("Avg Premium"), "fieldname": "avg_premium", "fieldtype": "Currency", "width": 130},
	]
	chart = auto_chart_for_columns(data, columns)
	return columns, data, None, chart
