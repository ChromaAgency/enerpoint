from .shared.domain import Many2oneRecord, OdooOptionalField
from typing import Union

TIMEFORMAT = "%Y-%m-%dT%H:%M:%S.%fZ"


def get_from_optional_field(record: OdooOptionalField) -> str:
    if record:
        return record
    return ''


def get_name_from_many2one(record: OdooOptionalField[Many2oneRecord]) -> str:
    if record:
        return record[1]
    return ''


def get_id_from_many2one(record: OdooOptionalField[Many2oneRecord]) -> Union[int, str]:
    if record:
        return record[0]
    return ''
