# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Fixed Asset Transfer", "fieldname": "name", "fieldtype": "Link", "options": "Fixed Asset Transfer", "width": "180px"}, {"label": "Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "FATR-.#####"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Fixed Asset", "fieldname": "fixed_asset", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset"}, {"label": "From Location", "fieldname": "from_location", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset Location"}, {"label": "To Location", "fieldname": "to_location", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset Location"}, {"label": "Transfer Owner", "fieldname": "transfer_owner", "fieldtype": "Link", "width": "140px", "options": "User"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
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
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabFixed Asset Transfer`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
