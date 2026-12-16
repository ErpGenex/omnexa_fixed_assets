frappe.query_reports['asset_work_order'] = {
	filters: [{"fieldname": "company", "fieldtype": "Link", "options": "Company", "label": "Company", "reqd": 0}, {"fieldname": "branch", "fieldtype": "Link", "options": "Branch", "label": "Branch", "reqd": 0}]
};
