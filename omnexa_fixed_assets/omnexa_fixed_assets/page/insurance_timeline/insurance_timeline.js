frappe.pages["insurance-timeline"].on_page_load = function (wrapper) {
	const page = frappe.ui.make_app_page({
		parent: wrapper,
		title: __("Insurance Timeline"),
		single_column: true,
	});

	const $main = $(page.main);
	$main.html(`
		<div class="frappe-card" style="padding:16px;">
			<div class="row" style="margin-bottom:12px;">
				<div class="col-md-4"><label>${__("Company")}</label>
					<input type="text" class="form-control omnexa-tl-company" data-fieldtype="Link" data-options="Company" /></div>
				<div class="col-md-3"><label>${__("From Date")}</label>
					<input type="date" class="form-control omnexa-tl-from" /></div>
				<div class="col-md-3"><label>${__("To Date")}</label>
					<input type="date" class="form-control omnexa-tl-to" /></div>
				<div class="col-md-2" style="padding-top:22px;">
					<button class="btn btn-primary btn-block omnexa-tl-load">${__("Load")}</button></div>
			</div>
			<div class="omnexa-timeline" style="border-left:3px solid var(--primary);padding-left:16px;"></div>
		</div>
	`);

	frappe.require("controls/link_control.bundle.js", () => {
		frappe.setup_link_autocompletion($main.find(".omnexa-tl-company"), {
			options: "Company",
		});
		{ const _sc = window.omnexa_core && omnexa_core.view_scope ? omnexa_core.view_scope.get() : {}; if (_sc.company) $main.find(".omnexa-tl-company").val(_sc.company); }
	});

	function render(events) {
		const $tl = $main.find(".omnexa-timeline").empty();
		if (!events.length) {
			$tl.html(`<p class="text-muted">${__("No insurance events found.")}</p>`);
			return;
		}
		events.forEach(e => {
			const color = e.type === "Claim" ? "danger" : "success";
			$tl.append(`
				<div style="margin-bottom:14px;">
					<span class="indicator ${color}"></span>
					<b>${frappe.datetime.str_to_user(e.date)}</b>
					<span class="label label-${e.status === 'Active' ? 'success' : 'default'}" style="margin:0 6px;">${e.type}</span>
					<a href="/app/${e.doctype.toLowerCase().replace(/ /g,'-')}/${encodeURIComponent(e.name)}">${e.label}</a>
					<div class="text-muted small">${e.detail || ""}${e.amount ? " · " + format_currency(e.amount) : ""}</div>
				</div>
			`);
		});
	}

	function load() {
		frappe.call({
			method: "omnexa_fixed_assets.api.get_insurance_timeline",
			args: {
				company: $main.find(".omnexa-tl-company").val() || null,
				from_date: $main.find(".omnexa-tl-from").val() || null,
				to_date: $main.find(".omnexa-tl-to").val() || null,
			},
			freeze: true,
			callback: r => render(r.message || []),
		});
	}

	$main.find(".omnexa-tl-load").on("click", load);
	load();
};
