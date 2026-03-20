from typing import TypedDict, Dict, Union


class SaleOrderLineRelatedRecords(TypedDict):
    order:   Dict[int, dict]   # sale.order records keyed by id
    partner: Dict[int, dict]   # res.partner records keyed by id
    product: Dict[int, dict]   # product.product records keyed by id


class SaleOrderLineApi(TypedDict):
    companyId: int
    companyName: str
    partnerId: int
    partnerName: str
    commercialPartnerId: int
    commercialPartnerName: str
    categoryId: int
    categoryName: str
    productId: int
    productName: str
    orderId: int
    orderName: str
    state: str
    priceUnit: float
    productUomQty: float
    taxExclude: float
    taxInclude: float
    dateOrder: str
    userId: Union[int, str]
    userName: str
    warehouseId: Union[int, str]
    warehouseName: str
    currencyId: int
    currencyName: str
    currencyRate: float
