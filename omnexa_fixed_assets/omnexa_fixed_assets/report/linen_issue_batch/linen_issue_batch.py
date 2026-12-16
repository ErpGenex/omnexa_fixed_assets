# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Linen Issue Batch", "fieldname": "name", "fieldtype": "Link", "options": "Linen Issue Batch", "width": "180px"}, {"label": "Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "LIB-.#####"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Hotel Property", "fieldname": "hotel_property", "fieldtype": "Link", "width": "140px", "options": "Hotel Property"}, {"label": "Linen Type", "fieldname": "linen_type", "fieldtype": "Select", "width": "140px", "options": "Bath Towel\nHand Towel\nFace Towel\nBath Mat\nBedsheet\nPillowcase\nDuvet\nBlanket\nMattress Protector\nStaff Uniform\nTable Linen\nKitchen Linen"}, {"label": "Department", "fieldname": "department", "fieldtype": "Select", "width": "140px", "options": "Housekeeping\nFood & Beverage\nKitchen\nSpa\nPool\nLaundry\nOther"}, {"label": "Status", "fieldname": "status", "fieldtype": "Select", "width": "140px", "options": "Open\nClosed"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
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
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabLinen Issue Batch`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
