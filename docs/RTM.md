# Requirement Traceability Matrix (RTM)

Bảng truy vết đảm bảo mọi yêu cầu nghiệp vụ (BRD) đều được chuyển hóa thành User Story và có Test Case kiểm chứng.

| Mã Yêu cầu (BRD) | Mô tả ngắn | User Story | Test Case | Trạng thái |
| :--- | :--- | :--- | :--- | :--- |
| KPI-01, KPI-02, KPI-03 | Tính đúng Doanh thu, Lợi nhuận gộp, Biên lợi nhuận theo chi nhánh | US-01 | TC-01, TC-02, TC-06, TC-10 | In Progress (Chờ UAT TC-10) |
| KPI-01 | Hiển thị Top 10 sản phẩm doanh thu cao nhất | US-02 | TC-02, TC-07 | In Progress (Chờ UAT TC-07) |
| BR-04 | Nạp & transform incremental không trùng lặp (Idempotency) | US-03 | TC-03, TC-05, TC-09 | Done |
| Scope - Snapshot | Lưu vết lịch sử thay đổi sản phẩm (SCD Type 2) | US-04 | TC-04 | Done |
| Objectives - Observability | Giám sát Airflow pipeline qua Prometheus & Grafana | US-05 | TC-08 | Done |
