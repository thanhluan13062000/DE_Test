# DE_Test — ETL Pipeline

## Mô tả
ETL pipeline tự động lấy data từ DummyJSON API, transform và lưu xuống CSV.

## Cấu trúc project

```
DE_Test/
├── main.py              # entrypoint, chạy toàn bộ pipeline
├── requirements.txt     # danh sách thư viện cần cài
└── src/
    ├── etl/
    │   ├── extract.py   # gọi API lấy data
    │   ├── transform.py # làm sạch, flatten data
    │   └── load.py      # lưu raw (JSON) và processed (CSV)
    └── utils/
        ├── helpers.py   # hàm gọi API dùng chung
        └── logger.py    # logging config
```

## Data source
[DummyJSON](https://dummyjson.com) — fake e-commerce API, gồm 3 bảng:
- `products` — 194 sản phẩm
- `users` — 208 người dùng
- `carts` — 99 giỏ hàng

## Cách chạy

### 1. Clone repo
```bash
git clone https://github.com/thanhluan13062000/DE_Test.git
cd DE_Test
```

### 2. Tạo virtual environment
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
venv\Scripts\activate     # Windows
```

### 3. Cài thư viện
```bash
pip install -r requirements.txt
```

### 4. Chạy pipeline
```bash
python main.py
```

## Output
```
data/
├── raw/          # data gốc từ API (JSON)
└── processed/    # data đã transform (CSV)
```

## Log
```
Pipeline tự động ghi log vào `logs/pipeline.log`
2026-05-27 09:03:18 | INFO | === BẮT ĐẦU EXTRACT ===
2026-05-27 09:03:19 | INFO | Lấy được 194 products
2026-05-27 09:03:20 | INFO | === TRANSFORM THÀNH CÔNG ===
```