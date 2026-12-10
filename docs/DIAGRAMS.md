# Sơ đồ Quy trình, Use Case & ERD (Dùng cho draw.io / Bizagi)

## 1. Quy trình AS-IS (Thủ công trước đây) vs TO-BE (Tự động hóa)

### AS-IS (Thủ công)
```mermaid
flowchart LR
    A[POS / KiotViet / Odoo / Excel] --> B[Xuất file CSV/Excel thủ công]
    B --> C[Analyst gộp & làm sạch bằng Excel/Python tay]
    C --> D{Kiểm tra số liệu?}
    D -- Lệch --> C
    D -- Khớp --> E[Cập nhật Power BI thủ công]
```

### TO-BE (Tự động hóa - Pharma Analytics Platform)
```mermaid
flowchart LR
    A[Raw CSVs] --> B[app.py: Batch Ingestion]
    B --> C[(Snowflake RAW)]
    C --> D[Airflow DAG: dbt run]
    D --> E[Airflow DAG: dbt snapshot & test]
    E --> F{dbt test PASS?}
    F -- Fail --> G[Alert / Stop Pipeline]
    F -- Pass --> H[(Snowflake MARTS)]
    H --> I[Streamlit / Power BI Dashboard]
    D -. Metrics .-> J[StatsD -> Prometheus -> Grafana]
```

## 2. Use Case Diagram (Tác nhân & Chức năng)
- **Quản lý chi nhánh (Branch Manager):** Xem doanh thu, biên lợi nhuận theo chi nhánh; Xem Top 10 sản phẩm.
- **Data Analyst / Category Manager:** Phân tích xu hướng, kiểm tra đơn bất thường (AOV spike), đối soát số liệu.
- **Analytics / Data Engineer:** Vận hành Airflow DAG, cấu hình `dbt` models/tests/snapshots, giám sát Grafana.

## 3. ERD — Star Schema (Tầng MARTS)
```mermaid
erDiagram
    FCT_SALES }o--|| DIM_BRANCHES : "branch_key"
    FCT_SALES }o--|| DIM_PRODUCTS : "product_key"
    FCT_SALES }o--|| DIM_CATEGORIES : "category_key"
    FCT_SALES }o--|| DIM_DATE : "date_key"
```
