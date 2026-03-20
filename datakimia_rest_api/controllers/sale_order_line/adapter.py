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
        'companyId':             d['company_id'][0] if d.get('company_id') else '',
        'companyName':           d['company_id'][1] if d.get('company_id') else '',
        'partnerId':             d['order_partner_id'][0] if d.get('order_partner_id') else '',
        'partnerName':           d['order_partner_id'][1] if d.get('order_partner_id') else '',
        'commercialPartnerId':   comm[0] if comm else '',
        'commercialPartnerName': comm[1] if comm else '',
        'categoryId':            categ[0] if categ else '',
        'categoryName':          categ[1] if categ else '',
        'productId':             d['product_id'][0] if d.get('product_id') else '',
        'productName':           d['product_id'][1] if d.get('product_id') else '',
        'orderId':               d['order_id'][0],
        'orderName':             d['order_id'][1],
        'state':                 d.get('state', ''),
        'priceUnit':             d.get('price_unit', 0.0),
        'productUomQty':         d.get('product_uom_qty', 0.0),
        'taxExclude':            d.get('price_subtotal', 0.0),
        'taxInclude':            d.get('price_total', 0.0),
        'dateOrder':             order['date_order'].strftime(TIMEFORMAT) if order.get('date_order') else '',
        'userId':                user[0] if user else '',
        'userName':              user[1] if user else '',
        'warehouseId':           warehouse[0] if warehouse else '',
        'warehouseName':         warehouse[1] if warehouse else '',
        'currencyId':            currency[0] if currency else '',
        'currencyName':          currency[1] if currency else '',
        'currencyRate':          order.get('usd_exchange_rate') or 0.0,
    }
