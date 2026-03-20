from ..utils import TIMEFORMAT
from .domain import SaleOrderLineApi, SaleOrderLineRelatedRecords


def add_tracking_field(records, records_dict, model_name, field_name, target_key):
    """Generic: bulk-fetch the latest mail.tracking.value body for a field on any model."""
    env = records.env
    field = env['ir.model.fields'].search([
        ('model', '=', model_name),
        ('name', '=', field_name),
    ], limit=1)

    tracking_by_id = {}
    if field:
        trackings = env['mail.tracking.value'].search([
            ('mail_message_id.res_id', 'in', records.ids),
            ('mail_message_id.model', '=', model_name),
            ('field_id', '=', field.id),
        ])
        for tracking in trackings:
            rid = tracking.mail_message_id.res_id
            if rid not in tracking_by_id:   # keep the latest (search order)
                tracking_by_id[rid] = tracking.mail_message_id.body or ''

    for d in records_dict:
        d[target_key] = tracking_by_id.get(d.get('id'), '')


def odoo_sale_order_line_to_api(d, related_records: SaleOrderLineRelatedRecords) -> SaleOrderLineApi:
    """Map an enriched line dict + related_records to the camelCase API shape."""
    order     = related_records['order'].get(d['order_id'][0], {})
    partner   = related_records['partner'].get(
                    order.get('partner_id', (None,))[0], {})
    product   = related_records['product'].get(d['product_id'][0], {})

    comm      = partner.get('commercial_partner_id', False)
    categ     = product.get('categ_id', False)
    user      = order.get('user_id', False)
    warehouse = order.get('warehouse_id', False)
    currency  = d.get('currency_id', False)

    return {
        'company':           d['company_id'] if d.get('company_id') else [False, ''],
        'partner':           d['order_partner_id'] if d.get('order_partner_id') else [False, ''],
        'commercialPartner':   comm if comm else [False, ''],
        'category':          categ if categ else [False, ''],
        'product':           d['product_id'] if d.get('product_id') else [False, ''],
        'order':             d['order_id'],
        'state':                 d.get('state', ''),
        'priceUnit':             d.get('price_unit', 0.0),
        'productUomQty':         d.get('product_uom_qty', 0.0),
        'taxExclude':            d.get('price_subtotal', 0.0),
        'taxInclude':            d.get('price_total', 0.0),
        'dateOrder':             order['date_order'].strftime(TIMEFORMAT) if order.get('date_order') else '',
        'user':              user if user else '',
        'warehouse':           warehouse if warehouse else [False, ''],
        'currency':            currency if currency else [False, ''],
        'currencyRate':          order.get('currency_rate') or 0.0,
    }
