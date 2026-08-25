# Tuần 10 — n8n + AI agents + database + Docker

> Workflow và code lưu trong `week_10/`. Tuần này ghép AI vào automation — đúng giao điểm của cả 4 JD: workflow thông minh gọi LLM, đọc/ghi database, chạy trong Docker.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Gọi LLM từ trong n8n: node AI, prompt có dữ liệu động, parse output JSON
- [ ] Giải thích AI agent là gì, dựng agent trong n8n có tool và memory
- [ ] Kết nối n8n với Supabase/PostgreSQL: đọc, ghi, làm giàu dữ liệu
- [ ] Chạy n8n bằng Docker, hiểu image/container/volume ở mức dùng được
- [ ] Trả lời rành mạch "khi nào dùng agent, khi nào dùng workflow cố định"

## 2. Lý thuyết cốt lõi

- **LLM trong workflow** = thay một node xử lý cứng bằng một node "hiểu ngôn ngữ": phân loại email, tóm tắt hội thoại, trích xuất thông tin (kỹ năng tuần 5 nguyên vẹn, chỉ đổi chỗ đứng). Quy tắc sống còn khi nhúng LLM vào automation: **luôn bắt output JSON và luôn có nhánh xử lý khi model trả sai định dạng** — automation chạy không người canh, một output lỗi có thể lan xuống cả chuỗi.
- **AI agent khác workflow cố định**: workflow = dây chuyền lắp ráp, các bước định sẵn, dữ liệu đi theo đường vẽ trước. Agent = nhân viên được giao **mục tiêu + hộp công cụ (tools)**, tự quyết định gọi công cụ nào, theo thứ tự nào, lặp đến khi xong. Agent mạnh hơn nhưng khó đoán hơn → **khó test hơn** — và đó là lý do kỹ năng evaluation (tuần 6-7) của bạn quý giá: bạn là người biết cách kiểm soát thứ khó đoán.
- **Khi nào dùng agent, khi nào workflow?** Quy tắc thực dụng: bài toán mô tả được thành các bước cố định → workflow (rẻ, ổn định, dễ debug). Bài toán mà đường đi phụ thuộc nội dung (câu hỏi khách đa dạng, cần tra cứu linh hoạt) → agent. **Sai lầm phổ biến**: dùng agent cho việc workflow làm được — đắt hơn, chậm hơn, khó đoán hơn mà không thêm giá trị.
- **Docker** = đóng cả phần mềm lẫn môi trường chạy vào một "hộp" (container) chạy giống hệt nhau ở mọi máy. 3 khái niệm đủ dùng: **image** (khuôn — bản đóng gói), **container** (hộp đang chạy — tạo từ image), **volume** (ổ dữ liệu gắn ngoài — để dữ liệu sống sót khi container bị xóa). JD Anduin Enablement ghi "Practical experience with Docker (containerization)" — mức cần là dùng thạo, không phải viết Dockerfile phức tạp.

## 3. Case study thực tế

**Tình huống**: (đúng mô hình sản phẩm mô tả trong JD fram^: *"users interact with an intelligent chat-based interface, while the system can retrieve and process company data, trigger workflows"*) Một công ty logistics muốn nhân viên hỏi bằng tiếng người: "Đơn của khách Minh Anh tuần này sao rồi?" và nhận câu trả lời từ dữ liệu thật, thay vì tự viết SQL.

**Giải pháp thực tế**: Một AI agent trong n8n với 3 tool: (1) tool truy vấn PostgreSQL tìm đơn hàng theo tên khách/mã đơn, (2) tool gọi API hãng vận chuyển lấy trạng thái mới nhất, (3) tool gửi email. Agent nhận câu hỏi → tự quyết: tra database trước → thấy đơn đang trễ → gọi API vận chuyển xác nhận → soạn câu trả lời, hỏi người dùng có muốn gửi email xin lỗi khách không.

**Phần ít ai để ý nhưng quyết định thành bại**: trước khi cho chạy thật, team xây **bộ eval 50 câu hỏi mẫu có đáp án** (từ dữ liệu test) và chạy regression mỗi khi đổi prompt của agent — vì agent trả lời sai về đơn hàng còn tệ hơn không có agent. Người đảm nhận phần này cần đúng bộ kỹ năng tuần 6-7 của bạn. **Đây là điểm bạn khác biệt với ứng viên chỉ biết kéo thả n8n.**

## 4. Kế hoạch 5 ngày

### Ngày 1 — LLM trong n8n (2h)

- **Lý thuyết (20')**: các node AI trong n8n (OpenAI node / HTTP Request tự gọi — dùng được với Groq/Gemini bằng base URL, như tuần 5).
- **Thực hành (100')**: Workflow "phân loại phản hồi khách": Webhook nhận `{"message": "..."}` → node AI phân loại (khiếu nại/hỏi thông tin/khen) + chấm mức khẩn cấp 1-5, bắt trả JSON → node Code validate JSON (sai định dạng → nhánh retry 1 lần → vẫn sai thì gắn nhãn "cần người xem") → IF khẩn cấp ≥ 4 báo Telegram ngay, còn lại ghi Sheets. Test với 10 tin nhắn đa dạng bằng script Python.
- **Sản phẩm**: `week_10/day_01_llm_node/workflow.json`.

### Ngày 2 — n8n + Supabase/PostgreSQL (2h)

- **Lý thuyết (20')**: node Postgres/Supabase trong n8n; credential dùng connection string tuần 3.
- **Thực hành (100')**: nâng workflow ngày 1: kết quả phân loại ghi vào bảng `feedback` trên Supabase thay vì Sheets; thêm nhánh: nếu tin nhắn nhắc mã đơn hàng (bắt bằng regex trong node Code) → SELECT bảng `orders` (tự tạo, seed 20 dòng) lấy trạng thái → đưa trạng thái vào prompt để câu trả lời có ngữ cảnh. Bạn vừa làm dạng "retrieve and process company data" trong JD fram^.
- **Sản phẩm**: `week_10/day_02_database/workflow.json` + SQL seed.

### Ngày 3 — AI Agent trong n8n (2h)

- **Lý thuyết (25')**: AI Agent node của n8n: chat model + tools + memory; agent tự chọn tool.
- **Thực hành (95')**: dựng agent "trợ lý đơn hàng" theo case study: 2 tool — tool 1 truy vấn bảng `orders` (dùng node Postgres làm tool), tool 2 gọi 1 API công khai (mô phỏng tra vận chuyển). Chat thử 10 câu từ dễ đến khó: "đơn DH005 sao rồi", "khách Minh Anh có mấy đơn", "so sánh 2 đơn của khách A" (buộc agent gọi tool nhiều lần), câu ngoài phạm vi (agent phải từ chối thay vì bịa). Quan sát execution log để **nhìn thấy** chuỗi suy nghĩ-gọi tool của agent.
- **Sản phẩm**: `week_10/day_03_agent/workflow.json` + `chat_log.md` nhận xét hành vi agent.

### Ngày 4 — Eval cho agent (2h)

- **Thực hành gần như toàn bộ (110')**: đây là ngày "ăn tiền" — nối kỹ năng tuần 7 vào agent tuần này:
  1. Viết bộ 20 câu test có đáp án mong đợi cho agent ngày 3 (dựa trên dữ liệu seed đã biết): 12 câu thường, 4 câu cần nhiều bước, 4 câu bẫy ngoài phạm vi.
  2. Gọi webhook của agent từ Python (chuyển agent sang trigger webhook hoặc dùng n8n API), thu câu trả lời.
  3. Chấm bằng harness tuần 7 (điều chỉnh scorer: kiểm tra câu trả lời chứa dữ kiện đúng từ database không, câu bẫy có bị từ chối đúng không).
  4. Sửa system prompt của agent theo kết quả → chạy lại → so sánh.
- **Sản phẩm**: `week_10/day_04_agent_eval/` — bằng chứng bạn làm được điều đa số "n8n builder" không làm được.

### Ngày 5 — Docker (2h)

- **Lý thuyết (30')**: image/container/volume; lệnh đủ dùng: `docker run`, `ps`, `logs`, `stop`, `docker compose up/down`.
- **Thực hành (90')**:
  1. Cài Docker Desktop. Chạy n8n chuẩn production-style bằng `docker compose`: file compose gồm service n8n + volume giữ dữ liệu. Tắt container, bật lại, xác nhận workflow không mất (nhờ volume).
  2. Import các workflow tuần 9-10 vào n8n bản Docker.
  3. Viết `week_10/day_05_docker/README.md`: giải thích từng dòng file compose bằng lời của bạn + 5 lệnh Docker hay dùng.
- **Sản phẩm**: `docker-compose.yml` + README — tick vào ô "Docker" của JD Anduin Enablement.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"AI agent khác workflow tự động thế nào? Khi nào dùng cái nào?"**
   → Ẩn dụ dây chuyền lắp ráp vs nhân viên được giao mục tiêu + quy tắc: đường đi cố định → workflow; đường đi phụ thuộc nội dung → agent; và cảnh báo sai lầm dùng agent cho việc workflow làm được (tốn kém, khó đoán). Nêu ví dụ 2 workflow bạn đã xây cho mỗi loại.
2. **"Làm sao test một AI agent?"**
   → Câu trả lời khiến bạn nổi bật: bộ test có đáp án từ dữ liệu seed đã biết + gọi agent qua webhook bằng code + scorer kiểm tra dữ kiện và hành vi từ chối + regression khi đổi prompt. Kể ngày 4 với số liệu.
3. **"Docker giải quyết vấn đề gì?"**
   → "Chạy trên máy em thì được mà" — đóng cả môi trường vào hộp, chạy đâu cũng như nhau. Phân biệt image/container/volume bằng ẩn dụ khuôn/bánh/hộp đựng. Kể việc dữ liệu n8n sống sót khi xóa container nhờ volume.
4. **"Nhúng LLM vào automation có rủi ro gì?"**
   → Output sai định dạng làm gãy chuỗi (→ validate + retry + nhánh "cần người xem"), hallucination lan vào dữ liệu (→ eval trước khi thả), chi phí và latency (→ chỉ dùng LLM ở bước thật sự cần).

## 6. Checklist tự đánh giá cuối tuần

- [ ] Workflow có LLM của bạn xử lý được cả trường hợp model trả JSON hỏng
- [ ] Agent 2 tool chạy được, và bạn giải thích được từng bước trong execution log
- [ ] Bộ eval agent 20 câu chạy tự động với báo cáo kết quả
- [ ] n8n chạy trong Docker với volume, tắt bật không mất dữ liệu

## 7. Đưa vào CV thế nào

> *"Xây dựng AI agent trên n8n với tool truy vấn PostgreSQL và gọi API ngoài; thiết kế bộ evaluation tự động 20+ test case để regression-test hành vi agent; triển khai n8n bằng Docker Compose với persistent volume."*
