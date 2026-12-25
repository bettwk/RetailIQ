"""Product domain model."""

class Product:
    def __init__(self, product_id: str, name: str, category: str, unit_price: float, unit_cost: float, supplier: str = ""):
        if unit_price <= 0:
            raise ValueError("Satis fiyati negatif veya 0 olamaz")
        if unit_cost < 0:
            raise ValueError("Maliyet fiyati negatif olamaz")

        self.product_id = product_id
        self.name = name
        self.category = category
        self.unit_price = unit_price
        self.unit_cost = unit_cost
        self.supplier = supplier

    def calculate_profit(self):
        return self.unit_price - self.unit_cost

    def calculate_profit_margin(self):
        return self.calculate_profit() * 100 / self.unit_price

    def update_price(self, new_unit_price):
        if new_unit_price <= 0:
            raise ValueError("Satis fiyati negatif veya 0 olamaz")
        self.unit_price = new_unit_price

    def get_product_info(self):
        return (
            f"ID: {self.product_id} | Ad: {self.name} | "
            f"Kategori: {self.category} | Maliyet: {self.unit_cost} | "
            f"Satis: {self.unit_price} | Tedarikci: {self.supplier}"
        )
