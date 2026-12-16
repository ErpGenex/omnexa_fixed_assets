# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Linen Laundry Cycle", "fieldname": "name", "fieldtype": "Link", "options": "Linen Laundry Cycle", "width": "180px"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Linen Item", "fieldname": "linen_item", "fieldtype": "Link", "width": "140px", "options": "Linen Item"}, {"label": "Laundry Vendor", "fieldname": "laundry_vendor", "fieldtype": "Data", "width": "140px"}, {"label": "Quality Result", "fieldname": "quality_result", "fieldtype": "Select", "width": "140px", "options": "Pass\nFail\nRepair\nDispose"}, {"label": "Cycle Number", "fieldname": "cycle_number", "fieldtype": "Float", "width": "140px"}, {"label": "Cycle Date", "fieldname": "cycle_date", "fieldtype": "Date", "width": "140px"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
	fields = [c["fieldname"] for c in columns if c["fieldname"] != "docstatus"] + ["docstatus"]
	conditions = []
	if True and filters.get("company"):
		conditions.append("company = %(company)s")
	if True and filters.get("branch"):
		conditions.append("branch = %(branch)s")
	date_field = "cycle_date"
	if date_field and filters.get("from_date") and filters.get("to_date"):
		conditions.append(date_field + " BETWEEN %(from_date)s AND %(to_date)s")
	where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
	data = frappe.db.sql(
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabLinen Laundry Cycle`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
