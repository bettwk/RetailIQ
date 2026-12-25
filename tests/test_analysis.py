import importlib

import pytest

ANALYSIS_MODULES = [
    "services.data_loader",
    "services.data_cleaner",
    "services.sales_analysis",
    "services.product_analysis",
    "services.statistics",
]


@pytest.mark.parametrize("module_name", ANALYSIS_MODULES)
def test_analysis_module_imports(module_name):
    assert importlib.import_module(module_name)
