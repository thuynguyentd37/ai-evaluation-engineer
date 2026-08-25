# Tuần 3 — SQL & data validation

> Code thực hành lưu trong `week_03/`. SQL xuất hiện trong cả 4 JD mục tiêu — đây là kỹ năng "không thương lượng" của AI Data Analyst.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Viết query SELECT với WHERE, ORDER BY, GROUP BY, JOIN — không nhìn mẫu
- [ ] Tạo project Supabase (PostgreSQL cloud miễn phí), tạo bảng, nạp dữ liệu
- [ ] Viết bộ query kiểm tra chất lượng dữ liệu: null, trùng lặp, giá trị ngoài miền, mất cân đối giữa 2 bảng
- [ ] Kết nối Python với PostgreSQL để chạy check tự động

## 2. Lý thuyết cốt lõi

- **Database vs file CSV**: CSV là 1 tờ giấy; database là tủ hồ sơ có khóa, có mục lục, nhiều người dùng cùng lúc, hàng triệu dòng vẫn tra cứu trong mili giây. Dữ liệu sản phẩm thật luôn nằm trong database.
- **SQL** = ngôn ngữ đặt câu hỏi cho database. So với pandas: pandas chạy trên máy bạn với dữ liệu đã tải về; SQL chạy ngay tại nơi dữ liệu sống. Làm việc thật thường là: *SQL lấy đúng phần cần → pandas phân tích sâu*.
- **4 lệnh chiếm 90% công việc**:
  - `SELECT ... FROM ... WHERE ...` — lọc
  - `GROUP BY` + `COUNT/AVG/SUM` — tổng hợp
  - `ORDER BY ... LIMIT` — xếp hạng
  - `JOIN` — ghép 2 bảng qua khóa chung (ví dụ: bảng `conversations` ghép bảng `ratings` qua `conversation_id`)
- **Data validation** = viết query mà kết quả mong đợi là **0 dòng**. Nếu query "tìm bản ghi lỗi" trả về dòng nào, đó là bug dữ liệu. Tư duy y hệt viết test case: xác định điều không được phép xảy ra, rồi kiểm tra nó không xảy ra.

## 3. Case study thực tế

**Tình huống**: (mô phỏng đúng JD Money Forward: "Detects and reports data anomalies, schema changes, missing data") Một công ty fintech train model phân loại giao dịch từ bảng `transactions`. Sau một đợt release, model bắt đầu phân loại sai hàng loạt. Team AI đổ lỗi cho model, tune mãi không khỏi.

**Điều tra thực tế**: Một QA data viết vài query kiểm tra và tìm ra thủ phạm trong 30 phút: team backend đổi đơn vị cột `amount` từ VND sang nghìn VND (schema change không báo ai) → toàn bộ giao dịch "đột nhiên" nhỏ đi 1.000 lần → model được train với thang cũ nên phân loại loạn. Query phát hiện: `SELECT AVG(amount), MIN(created_at::date) FROM transactions GROUP BY created_at::date ORDER BY 2` — thấy trung bình rơi 1.000 lần đúng ngày release.

**Bài học**: Lỗi AI rất thường có gốc rễ là lỗi **dữ liệu**, không phải model. Người phát hiện được điều này bằng SQL chính là "AI QA & Data Quality Specialist".

## 4. Kế hoạch 5 ngày

### Ngày 1 — Setup Supabase + SELECT/WHERE (2h)

- **Lý thuyết (25')**: database, bảng, dòng, cột, kiểu dữ liệu, primary key. Supabase là gì (PostgreSQL cloud + giao diện quản lý, free tier đủ học).
- **Thực hành (95')**:
  1. Tạo tài khoản Supabase, tạo project, mở SQL Editor.
  2. Tạo bảng `chat_logs` (cùng cấu trúc CSV tuần 2), import file `chat_logs.csv` tuần 2 bằng tính năng import của Supabase.
  3. Luyện 10 query SELECT/WHERE/ORDER BY/LIMIT: hội thoại rating 1, hội thoại chậm nhất, hội thoại của 1 topic...
- **Sản phẩm**: `week_03/day_01_setup/queries.sql` (lưu toàn bộ query đã viết, có comment).

### Ngày 2 — GROUP BY + hàm tổng hợp (2h)

- **Lý thuyết (20')**: `COUNT`, `AVG`, `MIN/MAX`, `GROUP BY`, `HAVING` (lọc sau khi nhóm).
- **Thực hành (100')**: làm lại toàn bộ phân tích pandas tuần 2 nhưng bằng SQL: rating trung bình theo topic, số hội thoại theo ngày, topic có rating trung bình < 3 (`HAVING`), phân bố rating (`GROUP BY user_rating`). So sánh kết quả với pandas để tự kiểm chứng.
- **Sản phẩm**: `week_03/day_02_groupby/queries.sql`.

### Ngày 3 — JOIN (2h)

- **Lý thuyết (25')**: INNER JOIN vs LEFT JOIN — giải thích bằng hình ảnh 2 danh sách ghép nhau; khi nào mất dòng, khi nào sinh NULL.
- **Thực hành (95')**:
  1. Tạo thêm bảng `topics` (topic_id, topic_name, owner_team) và bảng `escalations` (conversation_id, escalated_to_human, reason).
  2. Viết query: rating trung bình theo `owner_team` (JOIN 2 bảng); hội thoại rating thấp NHƯNG không được chuyển cho người thật (LEFT JOIN + WHERE ... IS NULL) — đây là "lỗ hổng quy trình" mà phân tích 1 bảng không thấy được.
- **Sản phẩm**: `week_03/day_03_join/queries.sql`.

### Ngày 4 — Data validation queries (2h)

- **Lý thuyết (20')**: 5 lớp kiểm tra chất lượng dữ liệu chuẩn ngành: **completeness** (đủ — không null/thiếu dòng), **uniqueness** (không trùng), **validity** (đúng miền giá trị), **consistency** (khớp giữa các bảng), **freshness** (dữ liệu mới có về đều không).
- **Thực hành (100')**: viết 1 query cho mỗi lớp trên bảng `chat_logs`, kỳ vọng mỗi query trả 0 dòng:
  1. Completeness: `bot_answer` null hoặc rỗng.
  2. Uniqueness: `conversation_id` xuất hiện > 1 lần.
  3. Validity: `user_rating` ngoài khoảng 1-5, `response_time_ms` âm.
  4. Consistency: `conversation_id` có trong `escalations` nhưng không có trong `chat_logs`.
  5. Freshness: ngày gần nhất có dữ liệu cách hôm nay > 1 ngày.
- **Sản phẩm**: `week_03/day_04_validation/validation_suite.sql`.

### Ngày 5 — Mini project: Data quality check tự động bằng Python (2h)

- **Thực hành toàn bộ (120')**:
  1. Cài thư viện kết nối (`pip install psycopg2-binary` hoặc dùng Supabase Python client), lấy connection string từ Supabase. **Lưu ý bảo mật**: để connection string trong file `.env`, thêm `.env` vào `.gitignore` — nhà tuyển dụng nhìn repo sẽ đánh giá điểm này.
  2. Viết `run_checks.py`: chạy lần lượt 5 query validation ngày 4, in báo cáo PASS/FAIL từng check kèm số dòng vi phạm.
  3. Cố tình chèn 1 dòng dữ liệu lỗi vào Supabase, chạy lại, xác nhận script bắt được.
- **Sản phẩm**: `week_03/day_05_auto_checks/run_checks.py` — tiền thân của "automated data quality checks" trong JD Money Forward.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"Khác nhau giữa INNER JOIN và LEFT JOIN?"**
   → INNER chỉ giữ dòng có mặt ở cả 2 bảng; LEFT giữ toàn bộ bảng trái, bên phải không khớp thì NULL. Nêu ứng dụng thật: "Em dùng LEFT JOIN + IS NULL để tìm hội thoại rating thấp mà chưa được escalate cho người thật."
2. **"Làm sao phát hiện dữ liệu bất thường trong pipeline?"**
   → Nêu 5 lớp: completeness, uniqueness, validity, consistency, freshness. Mỗi lớp 1 ví dụ query. Nhấn mạnh tư duy "query trả 0 dòng = pass" giống viết test case.
3. **"SQL và pandas, khi nào dùng cái nào?"**
   → SQL để lọc/tổng hợp ngay tại database (nhanh, không kéo dữ liệu thừa về máy); pandas khi cần phân tích linh hoạt, vẽ biểu đồ, hoặc logic phức tạp. Thực tế dùng cả hai nối tiếp nhau.
4. **"Schema change là gì, vì sao nguy hiểm cho hệ thống AI?"**
   → Kể lại case study cột `amount` đổi đơn vị: model không báo lỗi, chỉ âm thầm sai. Phòng ngừa: check tự động về phân phối giá trị (trung bình, min/max) theo ngày.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Viết được query JOIN 2 bảng + GROUP BY trong 5 phút, không tra cứu
- [ ] Nêu được 5 lớp data quality check kèm ví dụ query cho từng lớp
- [ ] `run_checks.py` chạy được trên Supabase thật và bắt được dữ liệu lỗi cố tình chèn vào
- [ ] Connection string nằm trong `.env`, không bị commit lên Git

## 7. Đưa vào CV thế nào

> *"Thiết kế bộ 5 lớp kiểm tra chất lượng dữ liệu (completeness, uniqueness, validity, consistency, freshness) bằng SQL trên PostgreSQL/Supabase, tự động hóa bằng Python để phát hiện sớm dữ liệu bất thường trước khi ảnh hưởng đến hệ thống AI."*
