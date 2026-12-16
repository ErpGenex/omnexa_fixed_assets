frappe.query_reports['fixed_asset_acquisition'] = {
	filters: [{"fieldname": "company", "fieldtype": "Link", "options": "Company", "label": "Company", "reqd": 0}, {"fieldname": "branch", "fieldtype": "Link", "options": "Branch", "label": "Branch", "reqd": 0}, {"fieldname": "from_date", "fieldtype": "Date", "label": "From Date", "reqd": 0, "default": "2026-12-01"}, {"fieldname": "to_date", "fieldtype": "Date", "label": "To Date", "reqd": 0, "default": "2026-12-16"}]
};
