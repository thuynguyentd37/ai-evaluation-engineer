# Tuần 2 — Python xử lý dữ liệu (file, JSON, CSV, pandas)

> Code thực hành lưu trong `week_02/`. Đây là tuần biến bạn từ "người viết được Python" thành "người xử lý được dữ liệu thật" — kỹ năng nền của mọi vị trí AI Data Analyst.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Đọc/ghi file text, CSV, JSON bằng Python
- [ ] Hiểu và thao tác thành thạo với JSON — định dạng dữ liệu số 1 khi làm việc với AI/API
- [ ] Dùng pandas để lọc, nhóm, đếm, thống kê một bảng dữ liệu vài nghìn dòng
- [ ] Phân tích log hội thoại chatbot và viết báo cáo chỉ ra vấn đề

## 2. Lý thuyết cốt lõi

- **JSON** = cách máy tính ghi dict/list của Python ra file để gửi qua mạng. Nhìn giống hệt dict Python (chỉ khác vài chi tiết: `true` thay vì `True`, không có dấu nháy đơn). Mọi API AI (OpenAI, Gemini...) đều nhận và trả JSON — thành thạo JSON là bắt buộc.
- **CSV** = file Excel dạng text thuần, mỗi dòng một bản ghi, phân cách bằng dấu phẩy. Dữ liệu test/log thường xuất ra CSV.
- **pandas DataFrame** = "Excel trong Python". Thay vì kéo thả pivot table, bạn viết 1 dòng lệnh: `df.groupby("error_type").size()`. Lợi thế: lặp lại được, chạy trên triệu dòng, đưa vào pipeline tự động được.
- Bốn thao tác pandas chiếm 80% công việc thực tế: **lọc** (`df[df["score"] < 3]`), **nhóm + đếm** (`groupby` + `size/mean`), **sắp xếp** (`sort_values`), **thống kê nhanh** (`describe`, `value_counts`).

## 3. Case study thực tế

**Tình huống**: Team vận hành chatbot CSKH của một sàn thương mại điện tử nhận phàn nàn "bot trả lời kém hẳn tuần này" nhưng không ai chỉ ra được cụ thể kém ở đâu. Log hội thoại có 40.000 dòng — không ai đọc nổi.

**Giải pháp thực tế**: Một analyst xuất log ra CSV, dùng pandas trong ~1 giờ: nhóm theo ngày → thấy điểm hài lòng rơi từ 4.2 xuống 3.1 đúng từ thứ Tư; lọc các hội thoại điểm thấp → 70% rơi vào chủ đề "đổi trả hàng"; đọc kỹ 20 mẫu → phát hiện bot trích dẫn chính sách đổi trả cũ (7 ngày thay vì 15 ngày) do knowledge base chưa cập nhật.

**Bài học**: Nhà tuyển dụng gọi kỹ năng này là "SQL and dataset analysis" (JD Money Forward). Quy trình luôn là: *tổng quan → thu hẹp → đọc mẫu → kết luận có số liệu*.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Đọc/ghi file + JSON (2h)

- **Lý thuyết (25')**: `open()` với `with`, đọc/ghi text. Module `json`: `json.load`, `json.dump`. So sánh JSON với dict Python.
- **Thực hành (95')**:
  1. Lấy 20 test case của tuần 1, ghi ra file `test_cases.json`, rồi viết script khác đọc lại và in ra.
  2. Viết tay 1 file JSON mô tả 3 hội thoại chatbot (mỗi hội thoại có `id`, `messages` là list các dict `{"role": ..., "content": ...}`) — đúng cấu trúc mà API OpenAI dùng thật.
- **Sản phẩm**: `week_02/day_01_json/`.

### Ngày 2 — CSV + tạo dữ liệu giả (2h)

- **Lý thuyết (20')**: module `csv`, `DictReader`/`DictWriter`. Vì sao cần dữ liệu giả (mock data) khi luyện tập và khi test.
- **Thực hành (100')**: viết script `generate_logs.py` sinh ngẫu nhiên (dùng `random`) file `chat_logs.csv` gồm 500 dòng: `conversation_id, date, topic, user_message, bot_answer, response_time_ms, user_rating (1-5)`. Cài chủ ý vài "lỗi" vào dữ liệu: một số rating thấp dồn vào 1 topic, một số bot_answer rỗng, một số response_time bất thường.
- **Sản phẩm**: `week_02/day_02_csv/generate_logs.py` + `chat_logs.csv`. File này dùng cho cả 3 ngày sau.

### Ngày 3 — pandas cơ bản (2h)

- **Lý thuyết (25')**: cài pandas (`pip install pandas`, thêm vào `requirements.txt`), DataFrame, đọc CSV bằng `pd.read_csv`, xem nhanh: `head()`, `info()`, `describe()`, `value_counts()`.
- **Thực hành (95')**: mở `chat_logs.csv`, trả lời bằng code: có bao nhiêu hội thoại? Rating trung bình? Topic nào nhiều nhất? Có bao nhiêu bot_answer rỗng? Response time cao nhất/thấp nhất?
- **Sản phẩm**: `week_02/day_03_pandas/explore.py`.

### Ngày 4 — Lọc, nhóm, phát hiện bất thường (2h)

- **Lý thuyết (20')**: lọc theo điều kiện, `groupby` + `mean/size`, `sort_values`, kết hợp nhiều điều kiện.
- **Thực hành (100')**:
  1. Rating trung bình theo từng topic — topic nào tệ nhất?
  2. Lọc toàn bộ hội thoại rating ≤ 2, xuất ra `low_rating.csv` để "review thủ công".
  3. Tìm các hội thoại response_time > trung bình + 2 lần độ lệch chuẩn (outlier đơn giản).
  4. Đếm số bot_answer rỗng theo ngày — có ngày nào tăng đột biến không?
- **Sản phẩm**: `week_02/day_04_analysis/analyze.py`.

### Ngày 5 — Mini project: Báo cáo phân tích log (2h)

- **Thực hành toàn bộ (120')**: viết `report.py` chạy 1 lệnh ra báo cáo hoàn chỉnh:
  1. Đọc `chat_logs.csv`, chạy toàn bộ phân tích ngày 3-4.
  2. In báo cáo ra màn hình **và** ghi ra `report.md`: tổng quan số liệu, top 3 vấn đề phát hiện được, kèm dẫn chứng số liệu, đề xuất hành động (ví dụ: "cần review lại knowledge base topic X").
  3. Thử đổi dữ liệu nguồn (chạy lại `generate_logs.py`) và xác nhận báo cáo vẫn chạy đúng — đây là tư duy "pipeline lặp lại được".
- **Sản phẩm**: `week_02/day_05_report/report.py` + `report.md` mẫu.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"JSON là gì? Khác gì XML/CSV?"**
   → JSON là định dạng trao đổi dữ liệu dạng key-value lồng nhau được, người đọc được, máy parse dễ. CSV chỉ phẳng dạng bảng; JSON biểu diễn được cấu trúc lồng (hội thoại chứa nhiều message). API hiện đại gần như toàn JSON.
2. **"Cho bạn 100.000 dòng log chatbot, bạn tìm vấn đề như thế nào?"**
   → Trả lời theo quy trình 4 bước của case study: tổng quan bằng `describe`/`value_counts` → nhóm theo chiều nghi ngờ (thời gian, chủ đề) → lọc nhóm tệ nhất và đọc 20-30 mẫu bằng mắt → kết luận kèm số liệu. Nêu ví dụ cụ thể bạn đã làm ở mini project.
3. **"Tại sao dùng pandas thay vì Excel?"**
   → Lặp lại được (chạy lại 1 lệnh khi có dữ liệu mới), xử lý được dữ liệu lớn hơn nhiều, tích hợp được vào pipeline tự động, và mọi bước phân tích đều có code làm bằng chứng — không phải "kéo thả không dấu vết".

## 6. Checklist tự đánh giá cuối tuần

- [ ] Viết tay được 1 file JSON mô tả hội thoại nhiều lượt, đúng cú pháp, không cần tra
- [ ] Đọc CSV vào pandas và trả lời được 5 câu hỏi thống kê trong 10 phút
- [ ] Giải thích được groupby hoạt động thế nào bằng lời
- [ ] Báo cáo `report.md` có ít nhất 3 phát hiện kèm số liệu

## 7. Đưa vào CV thế nào

> *"Phân tích 500+ log hội thoại chatbot bằng Python/pandas: phát hiện chủ đề có tỷ lệ đánh giá thấp bất thường và các phản hồi lỗi, xuất báo cáo tự động kèm đề xuất cải thiện."*
