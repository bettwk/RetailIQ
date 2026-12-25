"""Generate a fully synthetic retail dataset for RetailIQ.

Usage (from the project root):
    python scripts/generate_data.py

Writes data/products.csv, data/sales.csv and data/inventory.csv.
The same SEED always produces the same files.
"""

from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
START_DATE = pd.Timestamp("2025-12-01")
END_DATE = pd.Timestamp("2026-11-30")
OUTPUT_DIR = Path(__file__).resolve().parent.parent / "data"

BASE_DAILY_SALES = 15
ANNUAL_GROWTH = 0.10
DAILY_NOISE_SIGMA = 0.12
MONTHLY_PRICE_INCREASE = 0.02
POPULARITY_SIGMA = 0.6

BASE_DISCOUNT_PROBABILITY = 0.10
DISCOUNT_RATES = np.array([0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
DISCOUNT_RATE_WEIGHTS = np.array([0.30, 0.30, 0.18, 0.12, 0.06, 0.04])
DISCOUNT_EXTRA_UNIT_PROBABILITY = 0.30

WEEKDAY_FACTORS = {0: 0.85, 1: 0.85, 2: 0.90, 3: 0.95, 4: 1.10, 5: 1.40, 6: 1.25}
MONTH_FACTORS = {1: 0.85, 2: 0.88, 3: 1.05, 4: 0.95, 5: 1.00, 6: 1.05,
                 7: 1.10, 8: 1.10, 9: 1.00, 10: 0.95, 11: 1.05, 12: 1.10}

INVENTORY_LOOKBACK_DAYS = 30
SAFETY_FACTOR = 1.5
MIN_REORDER_LEVEL = 5
STOCK_STATUS_WEIGHTS = {"out_of_stock": 0.03, "critical": 0.10, "normal": 0.75, "overstock": 0.12}


@dataclass(frozen=True)
class CategoryProfile:
    name: str
    sales_share: float
    margin_range: tuple[float, float]
    quantity_p: float
    max_quantity: int
    perishable: bool
    lead_time_days: tuple[int, int]
    suppliers: tuple[str, ...]
    products: tuple[tuple[str, float], ...]
    month_factors: dict[int, float] = field(default_factory=dict)


@dataclass(frozen=True)
class SalesEvent:
    name: str
    start: str
    end: str
    traffic_factor: float
    discount_probability: float = BASE_DISCOUNT_PROBABILITY
    category_factors: dict[str, float] = field(default_factory=dict)


CATEGORIES = (
    CategoryProfile(
        name="Meyve & Sebze", sales_share=0.16, margin_range=(0.25, 0.40),
        quantity_p=0.55, max_quantity=5, perishable=True, lead_time_days=(1, 2),
        suppliers=("Bereket Hal Tedarik", "Yeşilvadi Tarım"),
        month_factors={6: 1.25, 7: 1.35, 8: 1.35, 12: 0.85, 1: 0.80, 2: 0.80},
        products=(
            ("Domates 1 kg", 45), ("Salatalık 1 kg", 40), ("Patates 1 kg", 30),
            ("Kuru Soğan 1 kg", 25), ("Elma 1 kg", 50), ("Muz 1 kg", 85),
            ("Portakal 1 kg", 45), ("Limon 1 kg", 55), ("Mandalina 1 kg", 50),
            ("Çilek 500 g", 90), ("Karpuz (adet)", 150), ("Sivri Biber 1 kg", 60),
            ("Marul (adet)", 30),
        ),
    ),
    CategoryProfile(
        name="Süt Ürünleri", sales_share=0.16, margin_range=(0.18, 0.30),
        quantity_p=0.60, max_quantity=4, perishable=True, lead_time_days=(1, 3),
        suppliers=("Akdere Süt", "Yayla Mandıra"),
        products=(
            ("Tam Yağlı Süt 1 L", 45), ("Laktozsuz Süt 1 L", 55), ("Süzme Yoğurt 1 kg", 95),
            ("Ayran 1 L", 40), ("Beyaz Peynir 500 g", 220), ("Kaşar Peyniri 400 g", 230),
            ("Labne 200 g", 75), ("Tereyağı 250 g", 190), ("Kefir 1 L", 70),
            ("Krem Peynir 180 g", 65), ("Lor Peyniri 500 g", 80), ("Yumurta 30'lu", 190),
            ("Meyveli Yoğurt 4x110 g", 70),
        ),
    ),
    CategoryProfile(
        name="Fırın", sales_share=0.16, margin_range=(0.30, 0.45),
        quantity_p=0.45, max_quantity=6, perishable=True, lead_time_days=(1, 1),
        suppliers=("Taşfırın Unlu Mamuller", "Altınbaşak Fırın"),
        products=(
            ("Somun Ekmek", 15), ("Tam Buğday Ekmeği", 35), ("Simit", 20),
            ("Ramazan Pidesi", 30), ("Peynirli Poğaça", 18), ("Açma", 20),
            ("Lavaş 10'lu", 45), ("Galeta 200 g", 40), ("Tost Ekmeği", 55),
            ("Kruvasan 4'lü", 70), ("Bazlama 5'li", 60), ("Dilimli Kek", 85),
        ),
    ),
    CategoryProfile(
        name="Et & Tavuk", sales_share=0.08, margin_range=(0.15, 0.25),
        quantity_p=0.75, max_quantity=3, perishable=True, lead_time_days=(2, 3),
        suppliers=("Ova Et Kombinası", "Pınar Piliç Tedarik"),
        month_factors={6: 1.15, 7: 1.20, 8: 1.15},
        products=(
            ("Dana Kıyma 1 kg", 780), ("Dana Kuşbaşı 1 kg", 850), ("Tavuk Göğüs 1 kg", 260),
            ("Tavuk Baget 1 kg", 170), ("Bütün Piliç 1 kg", 150), ("Tavuk Kanat 1 kg", 210),
            ("Kasap Köfte 500 g", 380), ("Sucuk 250 g", 260), ("Dana Sosis 500 g", 180),
            ("Hindi Füme 150 g", 95), ("Pastırma 100 g", 220), ("Somon Fileto 500 g", 520),
        ),
    ),
    CategoryProfile(
        name="İçecek", sales_share=0.14, margin_range=(0.20, 0.32),
        quantity_p=0.50, max_quantity=6, perishable=False, lead_time_days=(3, 5),
        suppliers=("Kaynak İçecek Dağıtım", "Serinsu Toptan"),
        month_factors={6: 1.40, 7: 1.60, 8: 1.55, 9: 1.15, 12: 0.90, 1: 0.80, 2: 0.80},
        products=(
            ("Kola 2,5 L", 75), ("Maden Suyu 6'lı", 60), ("Su 5 L", 30),
            ("Su 0,5 L 6'lı", 45), ("Portakal Suyu 1 L", 70), ("Şeftali Nektarı 1 L", 55),
            ("Siyah Çay 1 kg", 330), ("Türk Kahvesi 100 g", 120), ("Filtre Kahve 250 g", 290),
            ("Soğuk Çay 1,5 L", 55), ("Enerji İçeceği 250 ml", 50), ("Limonata 1 L", 50),
            ("Gazoz 1 L", 35),
        ),
    ),
    CategoryProfile(
        name="Atıştırmalık", sales_share=0.12, margin_range=(0.28, 0.42),
        quantity_p=0.55, max_quantity=5, perishable=False, lead_time_days=(4, 7),
        suppliers=("Lezzet Gıda Pazarlama", "Kuruyemişçi Toptan"),
        month_factors={7: 1.10, 8: 1.10, 12: 1.15},
        products=(
            ("Patates Cipsi 150 g", 65), ("Sütlü Çikolata 80 g", 50), ("Bitter Çikolata 80 g", 55),
            ("Fındıklı Gofret", 35), ("Kakaolu Bisküvi", 50), ("Tuzlu Kraker", 30),
            ("Karışık Kuruyemiş 200 g", 180), ("Antep Fıstığı 150 g", 260), ("Lokum 500 g", 160),
            ("Dondurma 500 ml", 120), ("Mısır Cipsi 110 g", 55), ("Fındık Kreması 400 g", 190),
            ("Paket Kek", 40),
        ),
    ),
    CategoryProfile(
        name="Temel Gıda", sales_share=0.10, margin_range=(0.12, 0.25),
        quantity_p=0.65, max_quantity=4, perishable=False, lead_time_days=(5, 7),
        suppliers=("Anadolu Bakliyat", "Ege Yağ Sanayi", "Merkez Gıda Toptan"),
        month_factors={1: 1.10, 2: 1.10, 7: 0.90, 8: 0.90},
        products=(
            ("Baldo Pirinç 1 kg", 85), ("Spagetti Makarna 500 g", 30), ("Kırmızı Mercimek 1 kg", 75),
            ("Nohut 1 kg", 80), ("Pilavlık Bulgur 1 kg", 45), ("Ayçiçek Yağı 5 L", 450),
            ("Zeytinyağı 1 L", 550), ("Toz Şeker 1 kg", 45), ("Buğday Unu 5 kg", 140),
            ("Domates Salçası 830 g", 95), ("Sofra Tuzu 750 g", 15), ("Çiçek Balı 450 g", 260),
        ),
    ),
    CategoryProfile(
        name="Temizlik & Bakım", sales_share=0.08, margin_range=(0.30, 0.45),
        quantity_p=0.75, max_quantity=3, perishable=False, lead_time_days=(5, 7),
        suppliers=("Parlak Kimya Dağıtım", "Hijyen Toptan"),
        products=(
            ("Toz Deterjan 6 kg", 600), ("Bulaşık Deterjanı 750 ml", 70),
            ("Bulaşık Makinesi Tableti 40'lı", 380), ("Çamaşır Suyu 2,5 L", 65),
            ("Yüzey Temizleyici 1 L", 75), ("Tuvalet Kağıdı 16'lı", 260), ("Kağıt Havlu 6'lı", 150),
            ("Şampuan 500 ml", 150), ("Duş Jeli 500 ml", 120), ("Diş Macunu 75 ml", 85),
            ("Sıvı Sabun 1,5 L", 95), ("Islak Mendil 90'lı", 45),
        ),
    ),
)

EVENTS = (
    SalesEvent("Yılbaşı alışverişi", "2025-12-26", "2025-12-31", 1.50, 0.20,
               {"Atıştırmalık": 1.80, "İçecek": 1.60, "Et & Tavuk": 1.30}),
    SalesEvent("Ramazan", "2026-02-19", "2026-03-16", 1.15, 0.15,
               {"Fırın": 1.40, "Temel Gıda": 1.25, "Süt Ürünleri": 1.15, "Et & Tavuk": 1.20}),
    SalesEvent("Ramazan Bayramı hazırlığı", "2026-03-17", "2026-03-19", 1.60, 0.25,
               {"Atıştırmalık": 1.80, "Temizlik & Bakım": 1.50}),
    SalesEvent("Ramazan Bayramı", "2026-03-20", "2026-03-22", 0.70),
    SalesEvent("Kurban Bayramı hazırlığı", "2026-05-23", "2026-05-26", 1.40, 0.20,
               {"Temizlik & Bakım": 1.40, "İçecek": 1.30, "Temel Gıda": 1.20}),
    SalesEvent("Kurban Bayramı", "2026-05-27", "2026-05-30", 0.70, BASE_DISCOUNT_PROBABILITY,
               {"Et & Tavuk": 0.40}),
    SalesEvent("Okula dönüş", "2026-09-07", "2026-09-14", 1.10, 0.15,
               {"Atıştırmalık": 1.30, "Fırın": 1.20, "Süt Ürünleri": 1.15}),
    SalesEvent("Efsane Cuma", "2026-11-27", "2026-11-29", 1.70, 0.50,
               {"Temizlik & Bakım": 1.60, "Temel Gıda": 1.40}),
)


def psychological_price(amount):
    return np.round(np.maximum(np.ceil(amount) - 0.05, 0.95), 2)


def months_until_end(day):
    return (END_DATE.year - day.year) * 12 + END_DATE.month - day.month


def build_products(rng):
    rows = []
    for category in CATEGORIES:
        for name, reference_price in category.products:
            unit_price = psychological_price(reference_price * rng.uniform(0.95, 1.05))
            margin = rng.uniform(*category.margin_range)
            rows.append({
                "product_id": f"P{len(rows) + 1:03d}",
                "name": name,
                "category": category.name,
                "unit_price": float(unit_price),
                "unit_cost": round(float(unit_price) * (1 - margin), 2),
                "supplier": str(rng.choice(category.suppliers)),
                "popularity": rng.lognormal(0, POPULARITY_SIGMA),
            })
    return pd.DataFrame(rows)


def active_events(day):
    return [event for event in EVENTS
            if pd.Timestamp(event.start) <= day <= pd.Timestamp(event.end)]


def daily_category_weights(day, events):
    weights = {}
    for category in CATEGORIES:
        weight = category.sales_share * category.month_factors.get(day.month, 1.0)
        for event in events:
            weight *= event.category_factors.get(category.name, 1.0)
        weights[category.name] = weight
    return weights


def build_sales(products, rng):
    profiles = {category.name: category for category in CATEGORIES}
    within_category_share = products["popularity"] / products.groupby("category")["popularity"].transform("sum")
    quantity_p = products["category"].map(lambda c: profiles[c].quantity_p).to_numpy()
    max_quantity = products["category"].map(lambda c: profiles[c].max_quantity).to_numpy()

    days = pd.date_range(START_DATE, END_DATE, freq="D")
    rows = []
    for day_index, day in enumerate(days):
        events = active_events(day)
        traffic = (BASE_DAILY_SALES
                   * WEEKDAY_FACTORS[day.weekday()]
                   * MONTH_FACTORS[day.month]
                   * (1 + ANNUAL_GROWTH * day_index / (len(days) - 1))
                   * np.prod([event.traffic_factor for event in events])
                   * rng.lognormal(0, DAILY_NOISE_SIGMA))
        sale_count = rng.poisson(traffic)
        if sale_count == 0:
            continue

        category_weights = daily_category_weights(day, events)
        product_weights = (within_category_share * products["category"].map(category_weights)).to_numpy()
        product_weights = product_weights / product_weights.sum()
        picked = rng.choice(len(products), size=sale_count, p=product_weights)

        discount_probability = max([BASE_DISCOUNT_PROBABILITY] + [e.discount_probability for e in events])
        has_discount = rng.random(sale_count) < discount_probability
        discounts = np.where(has_discount,
                             rng.choice(DISCOUNT_RATES, size=sale_count, p=DISCOUNT_RATE_WEIGHTS), 0.0)

        quantities = np.minimum(rng.geometric(quantity_p[picked]), max_quantity[picked])
        quantities += has_discount & (rng.random(sale_count) < DISCOUNT_EXTRA_UNIT_PROBABILITY)

        price_factor = (1 + MONTHLY_PRICE_INCREASE) ** months_until_end(day)
        prices = psychological_price(products["unit_price"].to_numpy()[picked] / price_factor)

        for i, product_index in enumerate(picked):
            rows.append({
                "date": day.date().isoformat(),
                "product_id": products.at[product_index, "product_id"],
                "quantity": int(quantities[i]),
                "unit_price": float(prices[i]),
                "discount": float(discounts[i]),
            })

    sales = pd.DataFrame(rows)
    sales.insert(0, "sale_id", [f"S{i:06d}" for i in range(1, len(sales) + 1)])
    return sales


def build_inventory(products, sales, rng):
    profiles = {category.name: category for category in CATEGORIES}
    lookback_start = (END_DATE - pd.Timedelta(days=INVENTORY_LOOKBACK_DAYS - 1)).date().isoformat()
    recent_units = (sales[sales["date"] >= lookback_start]
                    .groupby("product_id")["quantity"].sum()
                    .reindex(products["product_id"], fill_value=0))

    statuses = list(STOCK_STATUS_WEIGHTS)
    status_probabilities = list(STOCK_STATUS_WEIGHTS.values())
    rows = []
    for product, units in zip(products.itertuples(), recent_units.to_numpy()):
        profile = profiles[product.category]
        average_daily_units = units / INVENTORY_LOOKBACK_DAYS
        lead_time = rng.integers(profile.lead_time_days[0], profile.lead_time_days[1] + 1)
        reorder_level = max(MIN_REORDER_LEVEL, int(np.ceil(average_daily_units * lead_time * SAFETY_FACTOR)))

        status = rng.choice(statuses, p=status_probabilities)
        if status == "out_of_stock":
            stock = 0
        elif status == "critical":
            stock = int(rng.integers(1, reorder_level))
        elif status == "normal":
            stock = int(rng.integers(reorder_level, reorder_level * 4 + 1))
        else:
            stock = int(rng.integers(reorder_level * 5, reorder_level * 8 + 1))

        if status in ("out_of_stock", "critical"):
            days_since_restock = int(rng.integers(10, 31))
        elif profile.perishable:
            days_since_restock = int(rng.integers(0, 4))
        else:
            days_since_restock = int(rng.integers(2, 26))

        rows.append({
            "product_id": product.product_id,
            "stock_quantity": stock,
            "reorder_level": reorder_level,
            "last_restock_date": (END_DATE - pd.Timedelta(days=days_since_restock)).date().isoformat(),
        })
    return pd.DataFrame(rows)


def validate(products, sales, inventory):
    product_ids = set(products["product_id"])
    assert products["product_id"].is_unique
    assert sales["sale_id"].is_unique
    assert set(sales["product_id"]) <= product_ids
    assert set(inventory["product_id"]) == product_ids
    assert len(products) >= 100 and products["category"].nunique() >= 8 and len(sales) >= 5000
    assert (products["unit_cost"] < products["unit_price"]).all()
    assert (sales["quantity"] > 0).all() and sales["discount"].between(0, 0.30).all()
    assert (inventory["stock_quantity"] >= 0).all()


def print_summary(products, sales, inventory):
    sold = sales.merge(products[["product_id", "category"]], on="product_id")
    sold["revenue"] = sold["quantity"] * sold["unit_price"] * (1 - sold["discount"])
    dates = pd.to_datetime(sold["date"])
    daily = sold.groupby(dates)["revenue"].sum()
    weekend = daily[daily.index.day_of_week >= 5].mean()
    weekday = daily[daily.index.day_of_week < 5].mean()

    print(f"Ürün: {len(products)} | Kategori: {products['category'].nunique()} | Satış: {len(sales)}")
    print(f"Tarih aralığı: {sales['date'].min()} - {sales['date'].max()}")
    print(f"Satılmayan ürün sayısı: {len(set(products['product_id']) - set(sales['product_id']))}")
    print(f"İndirimli satış oranı: %{(sales['discount'] > 0).mean() * 100:.1f}")
    print(f"Günlük ortalama ciro - hafta içi: {weekday:,.0f} TL | hafta sonu: {weekend:,.0f} TL")
    print("\nAylık ciro (TL):")
    print(sold.groupby(dates.dt.to_period("M"))["revenue"].sum().round(0).to_string())
    print("\nKategori payları (ciro):")
    print((sold.groupby("category")["revenue"].sum() / sold["revenue"].sum() * 100).round(1)
          .sort_values(ascending=False).to_string())
    below_reorder = (inventory["stock_quantity"] < inventory["reorder_level"]).sum()
    print(f"\nStok: {(inventory['stock_quantity'] == 0).sum()} ürün tükenmiş, "
          f"{below_reorder} ürün yeniden sipariş seviyesinin altında")


def main():
    rng = np.random.default_rng(SEED)
    products = build_products(rng)
    sales = build_sales(products, rng)
    inventory = build_inventory(products, sales, rng)
    products = products.drop(columns="popularity")

    validate(products, sales, inventory)

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    products.to_csv(OUTPUT_DIR / "products.csv", index=False)
    sales.to_csv(OUTPUT_DIR / "sales.csv", index=False)
    inventory.to_csv(OUTPUT_DIR / "inventory.csv", index=False)

    print_summary(products, sales, inventory)
    print(f"\nDosyalar yazıldı: {OUTPUT_DIR}")


if __name__ == "__main__":
    main()
