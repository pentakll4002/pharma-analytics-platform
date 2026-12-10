# User Stories & Acceptance Criteria (Given / When / Then)

## US-01: Xem doanh thu và biên lợi nhuận theo chi nhánh
- **Vai trò:** Quản lý chi nhánh / Operations Manager
- **Mô tả:** Là một Quản lý chi nhánh, tôi muốn xem tổng doanh thu, lợi nhuận gộp và biên lợi nhuận gộp theo từng chi nhánh để đánh giá hiệu quả kinh doanh.
- **Tiêu chí nghiệm thu (Acceptance Criteria):**
  - **Given** dữ liệu bán hàng đã được nạp và chạy `dbt run` thành công vào `MARTS.FCT_SALES`,
  - **When** người dùng mở dashboard và chọn một chi nhánh cụ thể (hoặc xem toàn chuỗi),
  - **Then** dashboard hiển thị chính xác `Total Revenue`, `Gross Profit`, `Gross Margin %` và `Transactions` khớp với dữ liệu trong Snowflake.

## US-02: Theo dõi Top 10 sản phẩm đóng góp doanh thu cao nhất
- **Vai trò:** Category Manager / Data Analyst
- **Mô tả:** Là một Category Manager, tôi muốn biết Top 10 sản phẩm có doanh thu cao nhất để tối ưu danh mục hàng hóa (SKU-mix) và tồn kho.
- **Tiêu chí nghiệm thu:**
  - **Given** bảng `dim_products` và `fct_sales` đã được join đầy đủ,
  - **When** người dùng xem biểu đồ Top 10 Products trên dashboard,
  - **Then** hệ thống hiển thị đúng 10 sản phẩm sắp xếp giảm dần theo `item_revenue`.

## US-03: Kiểm soát chất lượng dữ liệu tự động trước khi lên báo cáo
- **Vai trò:** Analytics Engineer
- **Mô tả:** Là một Analytics Engineer, tôi muốn hệ thống tự động chạy `dbt test` sau mỗi lần transform để phát hiện sớm dữ liệu null, trùng lặp hoặc sai khóa ngoại.
- **Tiêu chí nghiệm thu:**
  - **Given** Airflow DAG `dbt_pipeline_dag` đã chạy xong bước `dbt run`,
  - **When** task `dbt_test` được thực thi,
  - **Then** toàn bộ 12 bài test (`unique`, `not_null`, `relationships`) phải PASS; nếu có lỗi, pipeline dừng lại và không cập nhật báo cáo sai.

## US-04: Lưu vết lịch sử thay đổi sản phẩm (SCD Type 2)
- **Vai trò:** Analytics Engineer / Data Analyst
- **Mô tả:** Là một Data Analyst, tôi muốn lưu lại lịch sử thay đổi tên/thông tin sản phẩm theo thời gian để đảm bảo báo cáo quá khứ không bị sai lệch.
- **Tiêu chí nghiệm thu:**
  - **Given** sản phẩm có sự thay đổi thuộc tính ở nguồn dữ liệu,
  - **When** `dbt snapshot` chạy `snap_products`,
  - **Then** bảng `SNAPSHOTS.snap_products` cập nhật `dbt_valid_to` cho dòng cũ và tạo dòng mới với `dbt_valid_from` là thời điểm hiện tại.

## US-05: Giám sát sức khỏe pipeline và SLA
- **Vai trò:** Data Engineer
- **Mô tả:** Là một Data Engineer, tôi muốn theo dõi thời gian chạy và tỷ lệ lỗi của Airflow DAG trên Grafana để phát hiện kịp thời khi pipeline bị chậm hoặc lỗi.
- **Tiêu chí nghiệm thu:**
  - **Given** Airflow đang bật StatsD Exporter và Prometheus đang scrape metrics,
  - **When** mở Grafana dashboard `airflow_overview`,
  - **Then** hiển thị đầy đủ trạng thái Scheduler, số lượng DAG/Task thành công và thất bại theo thời gian thực.
