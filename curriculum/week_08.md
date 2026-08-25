# Tuần 8 — Data pipeline & data quality testing

> Code thực hành lưu trong `week_08/`. Tuần này đáp thẳng vào nửa "Data Quality" của JD Money Forward: *"Validate data pipelines (ETL/ELT)... Detects and reports data anomalies, schema changes, missing data, or transformation errors"*.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Giải thích ETL/ELT là gì và vẽ được đường đi của dữ liệu từ nguồn đến model AI
- [ ] Viết một pipeline ETL nhỏ hoàn chỉnh bằng Python + SQL
- [ ] Cài kiểm tra chất lượng dữ liệu tự động vào từng chặng pipeline (theo phong cách Great Expectations)
- [ ] Phát hiện data drift — dữ liệu đổi tính chất âm thầm theo thời gian
- [ ] Test một pipeline như test một phần mềm: unit test cho hàm transform

## 2. Lý thuyết cốt lõi

- **ETL** = Extract (lấy dữ liệu từ nguồn: API, file, database) → Transform (làm sạch, đổi định dạng, tính toán) → Load (nạp vào đích: data warehouse, bảng phục vụ model). **ELT** = nạp thô vào trước, transform sau bằng SQL — xu hướng hiện đại. Với người test, khác biệt không quan trọng bằng nguyên tắc: **mỗi chặng đều có thể làm hỏng dữ liệu, nên mỗi chặng đều cần chốt kiểm tra**.
- **Vì sao pipeline lỗi nguy hiểm hơn code lỗi**: code lỗi thường văng exception — ồn ào, dễ thấy. Pipeline lỗi thường **im lặng**: dữ liệu vẫn chảy, chỉ là sai — thiếu 30% dòng, lệch múi giờ, nhân đôi bản ghi. Model AI ăn dữ liệu sai vẫn chạy bình thường, chỉ là trả lời ngu đi. Không ai biết cho đến khi khách phàn nàn.
- **Chốt kiểm tra (quality gate)** đặt ở 3 vị trí:
  1. **Sau Extract**: đủ số dòng chưa? Schema nguồn có đổi không (thêm/mất/đổi kiểu cột)?
  2. **Sau Transform**: logic biến đổi đúng chưa? (unit test với dữ liệu mẫu biết trước kết quả)
  3. **Sau Load**: đích khớp nguồn chưa? (đếm dòng, checksum, chạy 5 lớp validation của tuần 3)
- **Expectation (phong cách Great Expectations)** = khai báo "kỳ vọng" về dữ liệu thành luật chạy được: *cột `amount` không null, nằm trong [0, 10^9], cột `email` khớp regex, số dòng hôm nay ≥ 80% trung bình 7 ngày*. Rất giống viết test case — tester chuyển sang nghề này có lợi thế tự nhiên.
- **Data drift** = dữ liệu đổi phân phối theo thời gian dù pipeline không lỗi: khách trẻ hơn, câu hỏi dài hơn, xuất hiện chủ đề mới... Model train trên phân phối cũ sẽ yếu dần. Phát hiện bằng cách so phân phối hiện tại với phân phối chuẩn (baseline): trung bình, độ lệch, tỷ lệ theo nhóm.

## 3. Case study thực tế

**Tình huống**: Một công ty thương mại điện tử có model gợi ý sản phẩm, train lại hàng tuần từ pipeline: log web → làm sạch → bảng feature → train. Một ngày, team marketing đổi công cụ tracking, trường `product_id` từ dạng số (`12345`) thành dạng chuỗi có tiền tố (`SKU-12345`).

**Diễn biến**: Pipeline không văng lỗi — bước transform có dòng `try/except` nuốt lỗi parse, các dòng không parse được bị **lặng lẽ bỏ qua**. Kết quả: 40% dữ liệu click biến mất khỏi bảng train. Model tuần đó học từ dữ liệu méo, gợi ý lệch hẳn, doanh thu từ khối gợi ý giảm 12% trong 9 ngày trước khi có người truy ra nguyên nhân.

**Chốt chặn đáng lẽ phải có**: (1) sau Extract — cảnh báo schema change trên `product_id`; (2) sau Transform — luật "số dòng output ≥ 95% số dòng input, nếu không thì dừng pipeline và báo động"; (3) không bao giờ `except` mà nuốt lỗi im lặng — tối thiểu phải đếm và báo số dòng bị loại.

**Bài học**: câu "Early detection of data pipeline or dataset issues" trong mục Success Metrics của JD Money Forward chính là để ngăn kịch bản này.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Xây pipeline ETL nhỏ (2h)

- **Lý thuyết (25')**: ETL/ELT, sơ đồ dòng dữ liệu, 3 vị trí đặt chốt kiểm tra (mục 2).
- **Thực hành (95')**: viết pipeline `etl.py` 3 hàm rõ ràng:
  - `extract()`: đọc `chat_logs.csv` (tuần 2) + gọi 1 API công khai lấy thêm dữ liệu phụ (ví dụ tỷ giá — để có nguồn thứ 2).
  - `transform()`: chuẩn hóa ngày về ISO, lowercase topic, loại dòng trùng, thêm cột dẫn xuất `is_low_rating`.
  - `load()`: nạp vào bảng mới trên Supabase (tuần 3).
   Chạy đầu-cuối thành công 1 lần, chưa cần check gì.
- **Sản phẩm**: `week_08/day_01_etl/etl.py`.

### Ngày 2 — Unit test cho transform (2h)

- **Lý thuyết (20')**: unit test hàm transform = cho input nhỏ tự tạo, biết trước output đúng, assert từng biến đổi. Nguyên tắc: hàm transform nên **thuần** (nhận DataFrame, trả DataFrame, không đụng file/mạng) để test được dễ.
- **Thực hành (100')**: refactor `transform()` thành các hàm nhỏ thuần; viết `test_transform.py` bằng pytest ≥ 8 test: ngày lệch định dạng có được chuẩn hóa không, dòng trùng có bị loại không, rating 2 có ra `is_low_rating=True` không, dữ liệu rỗng có làm crash không, **dòng không parse được có bị đếm và báo cáo không** (bài học case study — không nuốt lỗi im lặng).
- **Sản phẩm**: `week_08/day_02_unit_tests/test_transform.py` chạy xanh.

### Ngày 3 — Expectations: chốt kiểm tra dữ liệu (2h)

- **Lý thuyết (25')**: khái niệm expectation; giới thiệu Great Expectations / pandera là công cụ công nghiệp (để nói chuyện phỏng vấn), nhưng ta tự viết mini-framework để hiểu bản chất.
- **Thực hành (95')**: viết `expectations.py` — mỗi expectation là 1 hàm nhận DataFrame trả `{"name": ..., "passed": bool, "detail": ...}`:
  1. `expect_columns_match(df, schema)` — bắt schema change.
  2. `expect_no_nulls(df, cols)`, `expect_values_between(df, col, lo, hi)`, `expect_unique(df, col)`.
  3. `expect_row_count_ratio(df_out, df_in, min_ratio=0.95)` — chính là chốt chặn của case study.
   Cắm vào `etl.py` tại 3 vị trí (sau extract/transform/load); bất kỳ expectation nào fail → pipeline dừng và in báo cáo, không nạp dữ liệu bẩn vào đích.
- **Sản phẩm**: `week_08/day_03_expectations/` — pipeline có 3 chốt kiểm tra hoạt động.

### Ngày 4 — Data drift (2h)

- **Lý thuyết (25')**: drift là gì, khác gì lỗi pipeline, so phân phối với baseline.
- **Thực hành (95')**:
  1. Sửa `generate_logs.py` tuần 2 để sinh "dữ liệu tháng mới" có drift chủ ý: topic mới chiếm 20%, độ dài tin nhắn tăng, tỷ lệ rating thấp tăng.
  2. Viết `drift_check.py`: so dữ liệu mới với baseline (dữ liệu cũ) — trung bình/độ lệch các cột số (cảnh báo nếu lệch > 2 độ lệch chuẩn), phân phối topic (cảnh báo nếu xuất hiện giá trị mới hoặc tỷ lệ nhóm đổi > 10 điểm %).
  3. Chạy và xác nhận bắt được cả 3 loại drift đã cài.
- **Sản phẩm**: `week_08/day_04_drift/drift_check.py` + báo cáo drift.

### Ngày 5 — Mini project: Pipeline "tự vệ" hoàn chỉnh + lịch chạy (2h)

- **Thực hành toàn bộ (120')**:
  1. Ghép tất cả: `pipeline.py` = ETL + 3 chốt expectations + drift check, kết quả mỗi lần chạy ghi vào bảng `pipeline_runs` trên Supabase (`run_at, status, checks_passed, checks_failed, detail`) — có lịch sử để truy vết.
  2. Diễn tập sự cố: tự phá dữ liệu nguồn theo 3 cách (đổi tên cột, xóa 30% dòng, chèn giá trị ngoài miền) → chạy pipeline → xác nhận từng sự cố bị chặn đúng chốt, có thông báo dễ hiểu.
  3. Viết `runbook.md`: mô tả pipeline, các chốt kiểm tra, ý nghĩa từng cảnh báo và việc cần làm khi gặp — đây là "tài liệu vận hành" mà JD Anduin gọi là playbook.
- **Sản phẩm**: `week_08/day_05_project/` — mảnh ghép lớn của capstone.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"ETL là gì? Bạn test một pipeline ETL như thế nào?"**
   → Định nghĩa ngắn + trả lời theo 3 chốt: sau extract test schema và số lượng; sau transform unit test logic với dữ liệu mẫu; sau load đối chiếu nguồn-đích. Cộng thêm: expectations tự động + lịch sử run để truy vết.
2. **"Kể một loại lỗi dữ liệu 'im lặng' và cách bắt nó."**
   → Kể case study `SKU-12345`: try/except nuốt lỗi làm mất 40% dữ liệu. Cách bắt: luật row-count ratio + không bao giờ nuốt lỗi không đếm.
3. **"Data drift khác data bug thế nào?"**
   → Bug = pipeline làm sai (sửa code là hết). Drift = pipeline đúng nhưng thế giới đổi (khách hàng đổi hành vi) — không "sửa" được, phải phát hiện sớm và cập nhật model/prompt. Cách phát hiện: so phân phối với baseline định kỳ.
4. **"Schema change là gì, phòng thế nào?"**
   → Nguồn đổi cấu trúc không báo trước. Phòng: expectation so cột + kiểu dữ liệu với schema chuẩn mỗi lần chạy, fail thì dừng pipeline ngay thay vì để dữ liệu bẩn chảy xuống.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Vẽ được sơ đồ ETL kèm 3 vị trí chốt kiểm tra trên giấy trong 3 phút
- [ ] Unit test transform chạy xanh, có test cho trường hợp dữ liệu hỏng
- [ ] Diễn tập 3 sự cố: cả 3 đều bị chặn đúng chốt với thông báo rõ
- [ ] `runbook.md` đủ để một người khác vận hành pipeline mà không cần hỏi bạn

## 7. Đưa vào CV thế nào

> *"Xây dựng pipeline ETL Python + PostgreSQL với 3 tầng quality gate (schema check, unit-tested transforms, row-count reconciliation) và cơ chế phát hiện data drift; diễn tập sự cố chứng minh pipeline chặn được dữ liệu hỏng trước khi ảnh hưởng hệ thống AI."*
