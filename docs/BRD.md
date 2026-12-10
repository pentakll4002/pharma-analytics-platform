# Business Requirements Document (BRD) — Pharma Analytics Platform

## 1. Bối cảnh (Background)
Chuỗi bán lẻ dược phẩm vận hành nhiều chi nhánh với dữ liệu bán hàng phát sinh hằng ngày từ hệ thống POS/ERP (nhiều file CSV/nguồn dữ liệu). Trước đây, việc tổng hợp báo cáo doanh thu, biên lợi nhuận và tồn kho thực hiện thủ công trên Excel, tốn nhiều thời gian, dễ sai lệch công thức và khó đối soát giữa các chi nhánh.

## 2. Mục tiêu (Objectives)
- Xây dựng hệ thống **Modern Data Stack** tự động hóa quy trình nạp, làm sạch và mô hình hóa dữ liệu (`raw -> staging -> intermediate -> marts`).
- Cung cấp **Single Source of Truth (SSOT)** trên Snowflake Cloud DWH phục vụ báo cáo BI (Streamlit / Power BI).
- Đảm bảo chất lượng dữ liệu (Data Quality) thông qua kiểm thử tự động (`dbt test`) và giám sát vận hành (Airflow + Prometheus + Grafana).

## 3. Phạm vi (Scope)
- **In-Scope:**
  - Dữ liệu giao dịch bán hàng theo chi nhánh, sản phẩm, danh mục, thời gian (`fct_sales`, `dim_products`, `dim_branches`, `dim_categories`, `dim_date`).
  - Lịch sử thay đổi thông tin sản phẩm (`snap_products` - SCD Type 2).
  - Dashboard phân tích doanh thu, lợi nhuận gộp, biên lợi nhuận và top sản phẩm.
- **Out-of-Scope:**
  - Tích hợp thanh toán trực tuyến real-time hoặc quản lý nhân sự/chấm công.

## 4. Chỉ số KPI cần theo dõi
| Mã KPI | Tên KPI | Công thức chuẩn | Tần suất |
| :--- | :--- | :--- | :--- |
| KPI-01 | Doanh thu thuần (Net Revenue) | `SUM(item_revenue)` | Ngày / Tháng |
| KPI-02 | Lợi nhuận gộp (Gross Profit) | `SUM(gross_profit)` | Ngày / Tháng |
| KPI-03 | Biên lợi nhuận gộp (Gross Margin %) | `SUM(gross_profit) / NULLIF(SUM(item_revenue), 0) * 100` | Ngày / Tháng |
| KPI-04 | Giá trị đơn trung bình (AOV) | `SUM(item_revenue) / COUNT(DISTINCT transaction_id)` | Ngày / Tháng |

## 5. Business Rules & Ngoại lệ (Exceptions)
- **BR-01 (Công thức Gross Margin):** Tính trên giá bán thực tế trừ giá vốn hàng bán (COGS), chưa bao gồm chi phí vận hành (OPEX).
- **BR-02 (Loại trừ đơn sỉ / bất thường khỏi Baseline):** Các đơn hàng sỉ hoặc đơn quà Tết một lần (one-off) có `AOV >= 3x` mức trung bình chi nhánh phải được gắn cờ/loại khỏi tập baseline khi chạy mô hình dự báo (forecast) để tránh làm lệch xu hướng tăng trưởng.
- **BR-03 (Đơn hoàn trả / hủy):** Không xóa bản ghi gốc để giữ audit trail; ghi nhận số lượng và doanh thu âm hoặc lọc qua cờ hợp lệ khi tính doanh thu thuần.
- **BR-04 (Dữ liệu trễ - Late-arriving data):** `fct_sales` chạy incremental theo `unique_key='transaction_id'` để cập nhật đúng giao dịch mà không gây trùng lặp.
