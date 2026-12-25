import importlib

import pytest

MODEL_MODULES = ["models.product", "models.sale", "models.inventory"]


@pytest.mark.parametrize("module_name", MODEL_MODULES)
def test_model_module_imports(module_name):
    assert importlib.import_module(module_name)
