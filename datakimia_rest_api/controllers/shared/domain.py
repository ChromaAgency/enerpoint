

from typing import Tuple, TypeVar, Union, Literal

OdooType = TypeVar('OdooType')

OdooOptionalField = Union[OdooType, Literal[False]]
Many2oneRecord  = Tuple[int, str]

