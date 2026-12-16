# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Fixed Asset Acquisition", "fieldname": "name", "fieldtype": "Link", "options": "Fixed Asset Acquisition", "width": "180px"}, {"label": "Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "FAA-.#####"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Fixed Asset", "fieldname": "fixed_asset", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset"}, {"label": "Asset name", "fieldname": "asset_name_display", "fieldtype": "Data", "width": "140px"}, {"label": "Credit account (cash / payables)", "fieldname": "credit_account", "fieldtype": "Link", "width": "140px", "options": "Chart of Account"}, {"label": "Supplier Reference", "fieldname": "supplier_reference", "fieldtype": "Data", "width": "140px"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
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
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabFixed Asset Acquisition`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
