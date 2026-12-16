# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Fixed Asset Write-Off", "fieldname": "name", "fieldtype": "Link", "options": "Fixed Asset Write-Off", "width": "180px"}, {"label": "Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "FAWO-.#####"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Fixed Asset", "fieldname": "fixed_asset", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset"}, {"label": "Journal Entry", "fieldname": "journal_entry", "fieldtype": "Link", "width": "140px", "options": "Journal Entry"}, {"label": "Asset Owner", "fieldname": "asset_owner", "fieldtype": "Link", "width": "140px", "options": "User"}, {"label": "Write-Off Amount", "fieldname": "write_off_amount", "fieldtype": "Currency", "width": "140px"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
	fields = [c["fieldname"] for c in columns if c["fieldname"] != "docstatus"] + ["docstatus"]
	conditions = []
	if True and filters.get("company"):
		conditions.append("company = %(company)s")
	if True and filters.get("branch"):
		conditions.append("branch = %(branch)s")
	date_field = "posting_date"
	if date_field and filters.get("from_date") and filters.get("to_date"):
		conditions.append(date_field + " BETWEEN %(from_date)s AND %(to_date)s")
	where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
	data = frappe.db.sql(
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabFixed Asset Write-Off`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
