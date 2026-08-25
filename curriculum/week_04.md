# Tuần 4 — API, JSON, webhook & API testing

> Code thực hành lưu trong `week_04/`. "REST APIs, webhooks, and JSON" là câu chữ xuất hiện nguyên văn trong JD của Anduin và fram^.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Giải thích API là gì, đọc hiểu tài liệu API bất kỳ và gọi thử bằng Postman
- [ ] Gọi API bằng Python `requests`: GET, POST, header, authentication, xử lý lỗi
- [ ] Viết bộ test tự động cho API: status code, cấu trúc response, dữ liệu, thời gian phản hồi
- [ ] Giải thích webhook là gì và dựng được một webhook receiver đơn giản

## 2. Lý thuyết cốt lõi

- **API** = "quầy phục vụ" của một hệ thống: bạn gửi yêu cầu theo đúng mẫu đơn (request), hệ thống trả kết quả (response). Không cần biết bếp nấu thế nào — chỉ cần biết menu (tài liệu API).
- **Giải phẫu 1 request**: URL (gửi đến đâu) + method (GET lấy dữ liệu / POST gửi dữ liệu / PUT sửa / DELETE xóa) + headers (thẻ căn cước: API key, kiểu dữ liệu) + body (nội dung, thường là JSON).
- **Giải phẫu 1 response**: status code + headers + body (JSON). Status code cần nhớ: `200` OK, `201` đã tạo, `400` request sai, `401` chưa xác thực, `403` không có quyền, `404` không tồn tại, `429` gọi quá nhiều (rất hay gặp với API AI), `500` server lỗi.
- **Webhook** = API ngược chiều. API: bạn chủ động hỏi ("polling"). Webhook: bạn đưa số điện thoại (URL của bạn), có chuyện thì **họ gọi bạn**. Ví dụ: khi khách thanh toán xong, cổng thanh toán bắn webhook vào hệ thống của bạn. n8n (tuần 9) dùng webhook làm trigger chính.
- **API testing khác gì test UI**: không có giao diện — kiểm tra hợp đồng (contract): đúng status code, đúng cấu trúc JSON, đúng kiểu dữ liệu, đúng nghiệp vụ, đủ nhanh. Tester giỏi API test có giá vì bug bắt được ở tầng API rẻ hơn nhiều bug bắt ở UI.

## 3. Case study thực tế

**Tình huống**: Một công ty tích hợp API của đối tác vận chuyển để tính phí ship. Team chỉ test happy path trên UI: nhập địa chỉ → thấy phí ship hiện ra → pass. Sau go-live, một số đơn hiện phí ship 0 đồng, công ty lỗ tiền ship hàng nghìn đơn.

**Điều tra thực tế**: API đối tác khi gặp địa chỉ không chuẩn hóa được thì trả `200 OK` nhưng body là `{"fee": null, "warning": "address_not_found"}`. Frontend gặp `null` hiển thị thành 0. Nếu có API test kiểm tra "field `fee` phải là số dương khi status 200" thì bug này bị chặn từ trước release.

**Bài học**: `200 OK` không có nghĩa là dữ liệu đúng. API testing phải kiểm tra **cả contract lẫn nghiệp vụ** — và với API AI, điều này còn quan trọng hơn vì LLM trả 200 kể cả khi nội dung sai hoàn toàn (đó là chủ đề tuần 6-7).

## 4. Kế hoạch 5 ngày

> Cả tuần dùng 2 API công khai miễn phí: [JSONPlaceholder](https://jsonplaceholder.typicode.com) (giả lập CRUD) và [restful-api.dev](https://restful-api.dev) hoặc [httpbin.org](https://httpbin.org) (soi request/response).

### Ngày 1 — Postman + đọc tài liệu API (2h)

- **Lý thuyết (25')**: giải phẫu request/response (mục 2). Cách đọc tài liệu API: tìm base URL, authentication, endpoint, tham số, ví dụ response.
- **Thực hành (95')**:
  1. Cài Postman. Gọi JSONPlaceholder: GET danh sách posts, GET 1 post, POST tạo post, DELETE.
  2. Với mỗi request, ghi vào bảng: method, URL, status code, quan sát body.
  3. Dùng httpbin.org/headers để nhìn thấy chính headers mình gửi đi.
- **Sản phẩm**: `week_04/day_01_postman/notes.md` + export Postman collection vào repo.

### Ngày 2 — Python requests (2h)

- **Lý thuyết (20')**: `pip install requests`; `requests.get/post`, `response.status_code`, `response.json()`, truyền `headers=`, `json=`, `timeout=`.
- **Thực hành (100')**: chuyển toàn bộ request ngày 1 sang Python. Thêm: in đẹp JSON bằng `json.dumps(..., indent=2)`, hàm `call_api(url, method, payload)` dùng chung, xử lý khi API chết (`try/except requests.exceptions.RequestException`, timeout).
- **Sản phẩm**: `week_04/day_02_requests/api_client.py`.

### Ngày 3 — API testing có cấu trúc với pytest (2h)

- **Lý thuyết (25')**: pytest là gì (`pip install pytest`): hàm bắt đầu bằng `test_`, dùng `assert`, chạy `pytest -v`. 4 tầng kiểm tra API: status code → schema (đủ field, đúng kiểu) → nghiệp vụ (giá trị hợp lệ) → hiệu năng (thời gian phản hồi).
- **Thực hành (95')**: viết `test_posts_api.py` cho JSONPlaceholder, tối thiểu 8 test: status 200 cho GET hợp lệ; 404 cho id không tồn tại; response có đủ field `userId/id/title/body`; `id` là int; list posts có đúng 100 phần tử; POST trả 201 và echo lại đúng dữ liệu gửi; thời gian phản hồi < 2 giây.
- **Sản phẩm**: `week_04/day_03_pytest/test_posts_api.py` — chạy `pytest -v` xanh toàn bộ.

### Ngày 4 — Authentication + webhook (2h)

- **Lý thuyết (25')**: 3 kiểu auth phổ biến: API key trong header (kiểu OpenAI: `Authorization: Bearer sk-...`), Basic auth, OAuth (chỉ cần hiểu khái niệm). Webhook: chiều ngược của API, cần 1 URL công khai để nhận.
- **Thực hành (95')**:
  1. Dùng httpbin.org/bearer luyện gửi Bearer token, quan sát 401 khi thiếu token.
  2. Tạo webhook receiver nhanh bằng [webhook.site](https://webhook.site) (không cần code): lấy URL, dùng Python POST dữ liệu JSON vào đó, xem dữ liệu hiện lên — bạn vừa "bắn webhook" đầu tiên.
  3. Bonus nếu còn giờ: dựng receiver local bằng Flask ~15 dòng nhận POST và in ra payload.
- **Sản phẩm**: `week_04/day_04_auth_webhook/send_webhook.py` + notes.

### Ngày 5 — Mini project: Test suite hoàn chỉnh + báo cáo (2h)

- **Thực hành toàn bộ (120')**:
  1. Chọn 1 public API khác tự đọc tài liệu (gợi ý: [openweathermap.org](https://openweathermap.org/api) — có API key free, để key trong `.env`).
  2. Viết bộ ≥ 10 test pytest phủ 4 tầng: status, schema, nghiệp vụ, hiệu năng. Bao gồm cả negative case: key sai → 401, tham số sai → 400/404.
  3. Chạy `pytest -v > test_report.txt`, viết `README.md` mô tả: API test là gì, các case đã phủ, cách chạy.
- **Sản phẩm**: `week_04/day_05_project/` — một mẫu API test suite đúng chuẩn đưa vào portfolio.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"API là gì? Giải thích cho người không làm kỹ thuật."**
   → Dùng ẩn dụ quầy phục vụ/menu. Nhà tuyển dụng Anduin đánh giá cao người "speaks both business and technical" — luyện giải thích đơn giản chính là luyện cho yêu cầu này.
2. **"Bạn test một API như thế nào?"**
   → Trình bày 4 tầng: status code, schema, nghiệp vụ, hiệu năng + negative case (sai key, sai tham số, payload rỗng). Kể case study phí ship 0 đồng để minh họa vì sao chỉ check status code là chưa đủ.
3. **"Webhook khác API thế nào? Cho ví dụ thực tế."**
   → API = mình chủ động hỏi; webhook = bên kia chủ động báo. Ví dụ: xác nhận thanh toán, tin nhắn mới vào chatbot. Nói thêm: "Trong n8n, webhook là trigger phổ biến nhất để khởi động workflow."
4. **"Status code 429 là gì, xử lý thế nào?"**
   → Too Many Requests — rất hay gặp khi gọi API LLM. Xử lý: retry có backoff (đợi tăng dần), giảm tốc độ gọi, cache kết quả.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Nhìn tài liệu 1 API lạ, gọi được request đầu tiên trong 15 phút
- [ ] Kể được ≥ 7 status code và ý nghĩa
- [ ] Bộ pytest ≥ 10 test chạy xanh, có cả negative case
- [ ] Giải thích được webhook cho người không làm kỹ thuật trong 30 giây

## 7. Đưa vào CV thế nào

> *"Xây dựng bộ API test tự động bằng Python + pytest phủ 4 tầng kiểm tra (status code, schema, business logic, hiệu năng) bao gồm negative case về authentication; thành thạo REST API, JSON, webhook và Postman."*
