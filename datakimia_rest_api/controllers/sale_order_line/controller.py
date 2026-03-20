from .adapter import odoo_sale_order_line_to_api
from .domain import SaleOrderLineApi, SaleOrderLineRelatedRecords
from odoo.http import Controller, route, request, Response
from typing import List
import json



class SaleOrder(Controller):

    @route('/datakimia_rest_api/sale_order_line', type='http', auth='api_key', methods=['GET'], cors='*', csrf=False)
    def sale_order(
        self,
        page=1,
        perPage=10,
        date_order_start=None,
        date_order_end=None,
        state=None,
        state_group=None,
    ):
        try:
            page = int(page)
            perPage = int(perPage)
        except ValueError as e:
            return Response(json.dumps({"error": f"Invalid page or perPage \n{e}"}), status=400)

        domain = []
        if date_order_start and date_order_end:
            domain.append(('order_id.date_order', '>=', date_order_start))
            domain.append(('order_id.date_order', '<=', date_order_end))
        if state and not state_group:
            domain.append(('state', '=', state))
        if state_group:
            states = states_by_group.get(state_group, [])
            domain.append(('state', 'in', states))

        SaleOrderLine = request.env['sale.order.line'].sudo()
        lines = SaleOrderLine.search(
            domain,
            order='id desc',
            limit=perPage if perPage > 0 else None,
            offset=(page - 1) * perPage,
        )
        lines_count = SaleOrderLine.search_count(domain)

        lines_dict: List[SaleOrderLineApi] = lines.read([])
        # add_tracking_field(lines, lines_dict, 'sale.order.line', 'field_name', 'target_key')

        related_records: SaleOrderLineRelatedRecords = {
            "order":   {r["id"]: r for r in lines.order_id.read(
                            ['date_order', 'partner_id', 'user_id',
                             'warehouse_id', 'usd_exchange_rate'])},
            "partner": {r["id"]: r for r in lines.order_id.partner_id.read(
                            ['commercial_partner_id'])},
            "product": {r["id"]: r for r in lines.product_id.read(
                            ['categ_id'])},
        }

        return Response(
            json.dumps({
                "result": [odoo_sale_order_line_to_api(d, related_records) for d in lines_dict],
                "pagination": {
                    "page": page,
                    "perPage": perPage,
                    "total_count": lines_count,
                    "count": len(lines),
                },
            }),
            headers={'Content-Type': 'application/json'},
        )
