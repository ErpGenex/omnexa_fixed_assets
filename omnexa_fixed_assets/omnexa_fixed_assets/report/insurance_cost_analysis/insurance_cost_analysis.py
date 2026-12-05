# Copyright (c) 2026, Omnexa and contributors
# License: MIT. See license.txt

import frappe
from frappe import _

from omnexa_core.omnexa_core.utils.report_charts import auto_chart_for_columns
from omnexa_fixed_assets.utils.report_filters import merge_navbar_report_filters


def execute(filters=None):
	filters = merge_navbar_report_filters(filters)

	conditions = ["ip.docstatus < 2"]
	values = {}
	if filters.get("company"):
		conditions.append("ip.company = %(company)s")
		values["company"] = filters.company
	if filters.get("branch"):
		conditions.append("ip.branch = %(branch)s")
		values["branch"] = filters.branch
	if filters.get("from_date"):
		conditions.append("ip.posting_date >= %(from_date)s")
		values["from_date"] = filters.from_date
	if filters.get("to_date"):
		conditions.append("ip.posting_date <= %(to_date)s")
		values["to_date"] = filters.to_date

	data = frappe.db.sql(
		f"""
		select
			YEAR(ip.posting_date) as year,
			ip.branch,
			ip.insurance_company,
			ip.coverage_type,
			count(*) as policy_count,
			sum(ip.annual_premium) as total_premium,
			avg(ip.annual_premium) as avg_premium
		from `tabInsurance Policy` ip
		where {' and '.join(conditions)}
		group by YEAR(ip.posting_date), ip.branch, ip.insurance_company, ip.coverage_type
		order by year desc, total_premium desc
		""",
		values,
		as_dict=True,
	)

	columns = [
		{"label": _("Year"), "fieldname": "year", "fieldtype": "Int", "width": 80},
		{"label": _("Branch"), "fieldname": "branch", "fieldtype": "Link", "options": "Branch", "width": 130},
		{"label": _("Insurer"), "fieldname": "insurance_company", "fieldtype": "Link", "options": "Insurance Company", "width": 170},
		{"label": _("Coverage"), "fieldname": "coverage_type", "fieldtype": "Link", "options": "Insurance Coverage Type", "width": 160},
		{"label": _("Policies"), "fieldname": "policy_count", "fieldtype": "Int", "width": 90},
		{"label": _("Total Premium"), "fieldname": "total_premium", "fieldtype": "Currency", "width": 140},
		{"label": _("Avg Premium"), "fieldname": "avg_premium", "fieldtype": "Currency", "width": 130},
	]
	chart = auto_chart_for_columns(data, columns)
	return columns, data, None, chart
