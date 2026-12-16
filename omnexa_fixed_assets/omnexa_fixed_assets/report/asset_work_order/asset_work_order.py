# Auto-generated standard list report (audit gap closure)
import frappe
from frappe import _


def execute(filters=None):
	filters = frappe._dict(filters or {})
	columns = [{"label": "Asset Work Order", "fieldname": "name", "fieldtype": "Link", "options": "Asset Work Order", "width": "180px"}, {"label": "Series", "fieldname": "naming_series", "fieldtype": "Select", "width": "140px", "options": "FAWO-.#####"}, {"label": "Company", "fieldname": "company", "fieldtype": "Link", "width": "140px", "options": "Company"}, {"label": "Activity", "fieldname": "activity", "fieldtype": "Link", "width": "140px", "options": "Activity"}, {"label": "Branch", "fieldname": "branch", "fieldtype": "Link", "width": "140px", "options": "Branch"}, {"label": "Core Work Order", "fieldname": "core_work_order", "fieldtype": "Data", "width": "140px"}, {"label": "Asset", "fieldname": "asset", "fieldtype": "Link", "width": "140px", "options": "Fixed Asset"}, {"label": "Work Order Type", "fieldname": "work_order_type", "fieldtype": "Select", "width": "140px", "options": "Corrective\nPreventive\nPredictive\nInspection-Triggered\nEmergency"}, {"label": "Priority", "fieldname": "priority", "fieldtype": "Select", "width": "140px", "options": "Low\nMedium\nHigh\nCritical"}, {"label": "Status", "fieldname": "docstatus", "fieldtype": "Data", "width": "90px"}]
	fields = [c["fieldname"] for c in columns if c["fieldname"] != "docstatus"] + ["docstatus"]
	conditions = []
	if True and filters.get("company"):
		conditions.append("company = %(company)s")
	if True and filters.get("branch"):
		conditions.append("branch = %(branch)s")
	date_field = null
	if date_field and filters.get("from_date") and filters.get("to_date"):
		conditions.append(date_field + " BETWEEN %(from_date)s AND %(to_date)s")
	where = (" WHERE " + " AND ".join(conditions)) if conditions else ""
	data = frappe.db.sql(
		"SELECT " + ", ".join("`" + f + "`" for f in fields) + " FROM `tabAsset Work Order`" + where + " ORDER BY creation DESC",
		filters, as_dict=True,
	)
	for row in data:
		row["docstatus"] = {0:"Draft",1:"Submitted",2:"Cancelled"}.get(row.get("docstatus"), row.get("docstatus"))
	return columns, data
