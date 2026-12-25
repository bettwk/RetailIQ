"""Sale domain model."""

class Sale:
    def __init__(self, sale_id: str, date: str, product_id: str, quantity: int, unit_price: float, discount: float, unit_cost: float):
        if discount > 1 or discount < 0:
            raise ValueError("Indirim orani 0 ile 1 arasinda olmali")
        if quantity <= 0:
            raise ValueError("Adet negatif veya 0 olamaz")
        if unit_price <= 0:
            raise ValueError("Guncel satis fiyati negatif veya 0 olamaz")
        if unit_cost <= 0:
            raise ValueError("Maliyet negatif veya sifir olamaz")

        self.sale_id = sale_id
        self.date = date
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        self.discount = discount
        self.unit_cost = unit_cost

    def calculate_gross_revenue(self):
        return self.unit_price * self.quantity

    def calculate_discount(self):
        return self.calculate_gross_revenue() * self.discount

    def calculate_net_revenue(self):
        return self.calculate_gross_revenue() - self.calculate_discount()

    def calculate_profit(self):
        return self.calculate_net_revenue() - (self.unit_cost * self.quantity)

    def get_sale_info(self):
        return (
            f"Satis ID: {self.sale_id} | Urun ID: {self.product_id} | "
            f"Tarih: {self.date} | Adet: {self.quantity} | "
            f"Birim Fiyat: {self.unit_price} | Indirim: %{self.discount * 100:.0f} | "
            f"Net Gelir: {self.calculate_net_revenue():.2f}"
        )
