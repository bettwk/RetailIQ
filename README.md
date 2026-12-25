# RetailIQ

Satış ve stok verilerini analiz eden, tahminler üreten ve doğal dille soru sorulabilen bir analiz platformu. Arayüz Streamlit ile geliştirilir.

> **Durum:** Başlangıç mimarisi. Arayüz iskeleti çalışıyor; modeller, analiz servisleri, veritabanı, grafikler, tahmin ve AI asistan henüz geliştirilmedi.

## Teknolojiler

| Alan | Teknoloji |
|---|---|
| Arayüz | Streamlit |
| Veri işleme ve analiz | Pandas, NumPy |
| Grafikler | Matplotlib (statik), Plotly (etkileşimli) |
| Veritabanı | SQLite |
| Tahmin | scikit-learn |
| AI asistan | Claude API (`anthropic`) |
| Test | pytest |

## Kurulum

Python 3.11 veya üzeri gerekir.

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
```

Ortam değişkenleri için `.env.example` dosyasını `.env` adıyla kopyalayıp değerleri doldurun:

```bash
copy .env.example .env        # Windows
cp .env.example .env          # macOS / Linux
```

| Değişken | Açıklama |
|---|---|
| `ANTHROPIC_API_KEY` | AI asistan için Claude API anahtarı |
| `CLAUDE_MODEL` | Kullanılacak Claude modeli |
| `DATABASE_PATH` | SQLite veritabanı dosyasının yolu |

`.env` dosyası `.gitignore` içindedir ve depoya eklenmez.

## Çalıştırma

```bash
streamlit run app.py
```

Uygulama tarayıcıda `http://localhost:8501` adresinde açılır.

## Testler

```bash
pytest
```

## Proje yapısı

```
RetailIQ/
├── app.py                     Streamlit giriş noktası ve sayfa menüsü
├── requirements.txt
├── .env.example
│
├── data/                      Ham CSV verileri
│   ├── sales.csv
│   ├── products.csv
│   └── inventory.csv
│
├── models/                    Alan sınıfları (Product, Sale, Inventory)
├── services/                  Veri yükleme, temizleme, analiz, istatistik, tahmin, AI asistan
├── visualization/             Matplotlib ve Plotly grafikleri
├── database/                  SQLite bağlantısı ve veri erişimi
├── views/                     Streamlit sayfaları
├── scripts/
│   └── generate_data.py       Sentetik veri seti üretici
└── tests/                     pytest testleri
```

### Katmanlar arası kurallar

- `models/` ve `services/` içindeki iş mantığı Streamlit'e bağımlı değildir; arayüz olmadan test edilebilir.
- `views/` yalnızca veriyi gösterir; hesaplama servislerde yapılır.
- `database/` veritabanı satırlarını model nesnelerine çevirir; modeller veritabanını bilmez.

### Veri dosyaları

`data/` klasöründeki veriler **tamamen sentetiktir** ve `scripts/generate_data.py` ile üretilir. Sabit seed (`42`) kullanıldığı için betik her çalıştırıldığında aynı dosyaları üretir:

```bash
python scripts/generate_data.py
```

| Dosya | Satır | Sütunlar |
|---|---|---|
| `products.csv` | 100 ürün, 8 kategori | `product_id, name, category, unit_price, unit_cost, supplier` |
| `sales.csv` | 6.133 satış (1 Aralık 2025 - 30 Kasım 2026) | `sale_id, date, product_id, quantity, unit_price, discount` |
| `inventory.csv` | 100 ürün | `product_id, stock_quantity, reorder_level, last_restock_date` |

- `product_id` (`P001`-`P100`) üç dosyada ortaktır.
- `sales.unit_price` satış anındaki fiyattır; fiyatlar ayda yaklaşık %2 artar. `products.unit_price` dönem sonundaki güncel fiyattır.
- `discount` bir **orandır** (`0.15` = %15 indirim). Satış tutarı: `quantity × unit_price × (1 − discount)`.
- Veride hafta sonu yoğunluğu, mevsimsellik (yaz aylarında içecek ve meyve artışı), Ramazan, Ramazan ve Kurban Bayramları, yılbaşı, okula dönüş ve Efsane Cuma dönemleri ile yıllık %10 büyüme trendi bulunur.

## Yol haritası

- [x] Proje mimarisi ve Streamlit iskeleti
- [x] Sentetik veri seti
- [ ] Alan modelleri (`models/`)
- [ ] Veri yükleme ve temizleme
- [ ] Satış, ürün ve stok analizleri
- [ ] SQLite entegrasyonu
- [ ] Plotly ile etkileşimli dashboard
- [ ] Satış tahmini
- [ ] Claude API ile AI asistan
- [ ] Rapor dışa aktarma
