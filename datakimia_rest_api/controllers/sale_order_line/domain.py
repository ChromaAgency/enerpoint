from typing import TypedDict, Dict, Union, List


class SaleOrderLineRelatedRecords(TypedDict):
    order:   Dict[int, dict]   # sale.order records keyed by id
    partner: Dict[int, dict]   # res.partner records keyed by id
    product: Dict[int, dict]   # product.product records keyed by id


class SaleOrderLineApi(TypedDict):
    company: List[Union[int, bool, str]]
    partner: List[Union[int, bool, str]]
    commercialPartner: List[Union[int, bool, str]]
    category: List[Union[int, bool, str]]
    product: List[Union[int, bool, str]]
    order: List[Union[int, bool, str]]
    state: str
    priceUnit: float
    productUomQty: float
    taxExclude: float
    taxInclude: float
    dateOrder: str
    user: Union[List[Union[int, bool, str]], str]
    warehouse: List[Union[int, bool, str]]
    currency: List[Union[int, bool, str]]
    currencyRate: float
