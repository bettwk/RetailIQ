import importlib

import pytest

INVENTORY_MODULES = ["models.inventory", "services.inventory_analysis"]


@pytest.mark.parametrize("module_name", INVENTORY_MODULES)
def test_inventory_module_imports(module_name):
    assert importlib.import_module(module_name)
