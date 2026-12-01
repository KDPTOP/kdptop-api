"""KDPTop API client: Amazon KDP book market data.

    from kdptop import KDPTop

    kdp = KDPTop(api_key="kdp_...")            # or set KDPTOP_API_KEY
    est = kdp.estimate_sales(bsr=4200, price=9.99)
    top = kdp.get_list(node_id=7538396011, list_type="best", limit=10)

Every operation of the API is a method, by its id in snake_case (kdp.get_book) or as the API names it
(kdp.call("getBook", asin="...")). No dependencies. Docs: https://kdptop.com/docs/api
"""
from .client import KDPTop, KDPTopError, VERSION
from ._operations import OPERATIONS

__all__ = ["KDPTop", "KDPTopError", "OPERATIONS", "VERSION"]
__version__ = VERSION
