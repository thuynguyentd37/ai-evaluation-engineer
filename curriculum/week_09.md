# Tuần 9 — n8n automation cơ bản

> Workflow export lưu trong `week_09/`. n8n được nêu đích danh trong 3/4 JD mục tiêu (2 vị trí Anduin và fram^). Tin tốt: với nền Python + API + JSON của 8 tuần qua, n8n với bạn sẽ rất nhẹ nhàng — nó chỉ là cách "vẽ" những thứ bạn đã biết code.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Cài và chạy n8n local, hiểu các khái niệm: node, trigger, execution, credential
- [ ] Xây workflow kết nối API bên ngoài, Google Sheets, Slack/Telegram
- [ ] Xử lý lỗi trong workflow: error branch, retry, thông báo khi fail
- [ ] Dùng webhook làm trigger — nhận dữ liệu từ hệ thống khác vào workflow
- [ ] Viết automation playbook: tài liệu mô tả workflow cho người khác vận hành

## 2. Lý thuyết cốt lõi

- **n8n là gì**: công cụ nối các dịch vụ với nhau bằng giao diện kéo-thả. Mỗi **node** là một bước (gọi API, đọc Sheets, gửi Slack, chạy đoạn code). Dữ liệu chảy từ node này sang node kia dưới dạng **JSON** — đúng thứ bạn đã thành thạo từ tuần 2.
- **Trigger** = node khởi động workflow. 3 loại chính: **Schedule** (chạy theo lịch — như cron), **Webhook** (hệ thống khác gọi vào — kiến thức tuần 4 dùng ngay), **Manual** (bấm nút, để dev/test).
- **Credential** = nơi n8n cất API key/mật khẩu, tách khỏi workflow — cùng triết lý với file `.env` bạn đã dùng. Không bao giờ hardcode key vào node.
- **Expression** = cách lấy dữ liệu từ node trước: `{{ $json.field_name }}`. Bản chất là truy cập JSON — bạn đã làm điều này bằng Python cả khóa.
- **Khi nào dùng n8n, khi nào viết code?** (câu phỏng vấn thật của fram^, JD ghi nguyên văn *"Evaluate when a problem is best solved with n8n and when custom code"*):
  - n8n thắng: kết nối nhiều dịch vụ có sẵn node (Sheets, Slack, CRM...), logic tuyến tính, cần người non-tech nhìn hiểu và tự sửa nhẹ, cần nhanh.
  - Code thắng: logic phức tạp/vòng lặp sâu, xử lý dữ liệu lớn, cần unit test kỹ, thuật toán riêng.
  - Thực tế hay lai: n8n làm khung điều phối, node Code (viết JavaScript/Python ngay trong n8n) xử lý phần khó.

## 3. Case study thực tế

**Tình huống**: (mô phỏng đúng JD Anduin AI Automation: "Partner with Sales & Marketing teams to map existing workflows, identify pain points") Team sales của một công ty B2B mỗi sáng làm tay chuỗi việc: mở hộp mail tìm form liên hệ mới từ website → copy thông tin vào Google Sheets → tra cứu thêm công ty của lead → viết tin nhắn tóm tắt gửi vào Slack cho sales phụ trách. Mất ~45 phút/ngày, hay sót lead vào cuối tuần.

**Giải pháp thực tế**: 1 workflow n8n: **Webhook trigger** (form website bắn thẳng vào) → node **HTTP Request** gọi API enrichment lấy thông tin công ty → node **Google Sheets** ghi dòng mới → node **IF** phân loại lead theo quy mô công ty → node **Slack** gửi tóm tắt vào đúng channel. Kèm **error branch**: bước enrichment lỗi thì vẫn ghi Sheets với ghi chú "cần tra tay" và báo channel riêng — không nuốt lỗi im lặng (bài học tuần 8 áp dụng nguyên xi).

**Kết quả**: lead vào Slack sau 30 giây kể cả nửa đêm, zero sót. Người xây workflow này viết 1 trang playbook để team sales tự vận hành — và đó chính xác là mô tả công việc của AI Automation Specialist tại Anduin.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Cài đặt + workflow đầu tiên (2h)

- **Lý thuyết (25')**: n8n là gì, node/trigger/execution, giao diện.
- **Thực hành (95')**:
  1. Chạy n8n local: `npx n8n` (cần Node.js) — mở `http://localhost:5678`.
  2. Workflow 1: Manual trigger → HTTP Request gọi API thời tiết/tỷ giá → node **Set** định dạng lại dữ liệu → xem execution log, soi JSON vào/ra từng node.
  3. Làm quen expression `{{ $json... }}`: lấy 1 field từ node trước hiển thị vào node sau.
  4. Export workflow ra JSON, lưu vào repo (thói quen cả tuần: mọi workflow đều export vào `week_09/`).
- **Sản phẩm**: `week_09/day_01_first_workflow/workflow.json` + notes.

### Ngày 2 — Schedule + Google Sheets + Slack/Telegram (2h)

- **Lý thuyết (20')**: credential trong n8n; kết nối tài khoản Google/Slack (hoặc Telegram bot — dễ setup hơn Slack cho tài khoản cá nhân).
- **Thực hành (100')**: Workflow 2 — "báo cáo tự động mỗi sáng": Schedule trigger 8:00 → HTTP Request lấy dữ liệu (API công khai tùy chọn) → node **IF** (chỉ báo khi có gì đáng chú ý) → ghi Google Sheets + gửi tin Telegram/Slack. Chạy thử bằng Manual trigger trước, rồi để schedule chạy thật.
- **Sản phẩm**: `week_09/day_02_schedule/workflow.json`.

### Ngày 3 — Webhook trigger + xử lý dữ liệu vào (2h)

- **Lý thuyết (20')**: webhook trong n8n: test URL vs production URL; kiến thức tuần 4 tái sử dụng toàn bộ.
- **Thực hành (100')**: Workflow 3 — "cổng nhận lead": Webhook trigger → node **Code** validate payload (đủ field chưa, email đúng dạng chưa — viết JavaScript ~10 dòng) → IF hợp lệ: ghi Sheets + báo Telegram; không hợp lệ: trả response 400 với thông báo lỗi. Test bằng chính script Python `send_webhook.py` tuần 4 của bạn — bắn payload đúng và payload hỏng, xác nhận cả 2 nhánh chạy đúng.
- **Sản phẩm**: `week_09/day_03_webhook/workflow.json` + script test.

### Ngày 4 — Error handling + retry (2h)

- **Lý thuyết (25')**: error workflow (workflow riêng chuyên hứng lỗi của các workflow khác), retry on fail của từng node, nguyên tắc "fail phải ồn ào": mọi workflow production đều phải có đường báo lỗi về người.
- **Thực hành (95')**:
  1. Bật retry (3 lần, delay tăng dần) cho các node HTTP.
  2. Tạo 1 error workflow: nhận lỗi từ bất kỳ workflow nào → gửi Telegram kèm tên workflow, node lỗi, message.
  3. Diễn tập: sửa URL của workflow 2 thành sai → chạy → xác nhận nhận được thông báo lỗi rõ ràng. Đổi lại URL đúng.
- **Sản phẩm**: `week_09/day_04_errors/error_workflow.json`.

### Ngày 5 — Mini project: Tái hiện case study + viết playbook (2h)

- **Thực hành toàn bộ (120')**:
  1. Xây trọn workflow "lead intake" của case study (thay API enrichment bằng 1 API công khai bất kỳ để mô phỏng bước tra cứu), đủ: webhook → validate → enrich (có error branch) → Sheets → IF phân loại → Telegram.
  2. Viết `playbook.md` theo format công nghiệp: mục đích workflow → sơ đồ các bước → input/output từng bước → các credential cần có → ý nghĩa từng cảnh báo lỗi → cách xử lý 3 sự cố thường gặp → người liên hệ. (JD Anduin: *"Document workflows, integration logic, and automation playbooks"* — playbook này là bằng chứng trực tiếp.)
- **Sản phẩm**: `week_09/day_05_project/workflow.json` + `playbook.md`.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"Khi nào bạn dùng n8n, khi nào viết code?"**
   → Trả lời theo khung mục 2 + chốt bằng phương án lai (n8n điều phối, node Code xử lý logic khó). Nêu ví dụ cụ thể từ workflow bạn đã xây. Đây là câu fram^ ghi thẳng trong JD.
2. **"Workflow của bạn đang chạy production thì lỗi giữa chừng, chuyện gì xảy ra?"**
   → Câu này lọc người mới. Trả lời: node có retry với backoff; qua retry vẫn fail thì error workflow bắn cảnh báo kèm ngữ cảnh; dữ liệu dở dang được đánh dấu để chạy bù; và nguyên tắc thiết kế "fail ồn ào, không nuốt lỗi im lặng".
3. **"Bạn bàn giao workflow cho team non-tech vận hành thế nào?"**
   → Kể về playbook ngày 5: tài liệu + đặt tên node rõ nghĩa + cảnh báo lỗi viết bằng ngôn ngữ người thường + hướng dẫn xử lý sự cố thường gặp.
4. **"Webhook test URL và production URL trong n8n khác gì nhau?"**
   → Test URL chỉ sống khi đang bấm "listen" trong editor, dùng để debug; production URL sống khi workflow được activate. Quên activate là lỗi kinh điển của người mới.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Xây được workflow webhook → validate → gọi API → ghi Sheets → báo Telegram trong 30 phút không cần xem lại hướng dẫn
- [ ] Mọi workflow đều có đường báo lỗi và đã diễn tập lỗi thật
- [ ] 5 workflow đã export JSON vào repo
- [ ] Playbook đủ để người không biết n8n vận hành được workflow

## 7. Đưa vào CV thế nào

> *"Thiết kế và vận hành workflow tự động hóa bằng n8n: webhook intake, tích hợp API bên ngoài, Google Sheets, Slack/Telegram; error handling với retry + error workflow tập trung; viết automation playbook bàn giao cho team vận hành."*
