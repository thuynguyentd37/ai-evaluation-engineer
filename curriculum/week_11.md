# Tuần 11 — Capstone project: Hệ thống đánh giá & giám sát chất lượng chatbot

> Toàn bộ code lưu trong `capstone/`. Đây là dự án bạn sẽ đặt lên đầu CV và kể trong mọi buổi phỏng vấn. Nó không phải bài tập mới — nó là **lắp ráp có chủ đích** mọi thứ bạn đã xây trong 10 tuần.

## 1. Bài toán

Bạn đóng vai AI Quality Engineer của một công ty fintech vừa ra mắt **chatbot CSKH ngân hàng**. Nhiệm vụ: xây hệ thống trả lời được 3 câu hỏi mà mọi sếp sẽ hỏi:

1. **Chatbot đang tốt đến đâu?** — đo bằng số, không cảm tính.
2. **Bản cập nhật mới có làm nó tệ đi không?** — regression trước khi release.
3. **Nếu nó tệ đi trong lúc chạy thật, bao lâu ta biết?** — giám sát tự động, báo động sớm.

## 2. Kiến trúc hệ thống

```mermaid
flowchart TB
    subgraph target [Hệ thống được đánh giá]
        bot["Chatbot RAG ngân hàng (tuần 5, 7)"]
        docs[5 tài liệu chính sách]
        docs --> bot
    end
    subgraph evalCore [Eval harness - Python]
        golden["Golden dataset 100+ case (tuần 6)"]
        runner["Runner gọi bot qua API (tuần 4)"]
        scorer1["Lớp 1: Rule-based scorer (tuần 1)"]
        scorer2["Lớp 2: LLM-as-judge đã hiệu chuẩn (tuần 7)"]
        golden --> runner --> scorer1 --> scorer2
    end
    subgraph storage [Lưu trữ - Supabase/PostgreSQL]
        results[Bảng eval_runs + eval_results]
        quality["Data quality checks (tuần 3, 8)"]
        results --> quality
    end
    subgraph automation [Giám sát - n8n]
        schedule["Schedule trigger chạy eval hằng ngày (tuần 9)"]
        alert["So sánh với baseline, lệch thì báo Telegram/Slack"]
        report["Báo cáo tuần tự động"]
        schedule --> alert --> report
    end
    bot --> runner
    scorer2 --> results
    storage --> automation
```

## 3. Yêu cầu chức năng (definition of done)

| # | Thành phần | Yêu cầu | Từ tuần |
|---|---|---|---|
| 1 | Chatbot mục tiêu | RAG bot trả lời từ 5 tài liệu chính sách, expose qua API/webhook | 5, 7 |
| 2 | Golden dataset | ≥ 100 case, 4 nhóm (thường/khó/hiểm/ngoài phạm vi), có version Git | 6 |
| 3 | Eval harness | Chạy 1 lệnh: gọi bot toàn bộ dataset → chấm 2 lớp → ghi kết quả vào PostgreSQL | 7 |
| 4 | LLM judge | Đã hiệu chuẩn với ≥ 20 case chấm tay, có số liệu độ khớp trong tài liệu | 7 |
| 5 | Faithfulness | Đo riêng cho nhóm câu trong tài liệu; câu ngoài tài liệu phải bị từ chối | 7 |
| 6 | Database | Schema tử tế: `eval_runs` (mỗi lần chạy), `eval_results` (từng case), có data quality check | 3, 8 |
| 7 | n8n giám sát | Schedule chạy eval hằng ngày qua webhook → so pass-rate với baseline → lệch quá ngưỡng thì báo Telegram kèm top case fail | 9, 10 |
| 8 | Regression demo | Tài liệu hóa 1 lần "release": đổi prompt bot → harness bắt được thụt lùi ở 1 nhóm → sửa → xanh lại | 7 |
| 9 | Tài liệu | README (kiến trúc, cách chạy, screenshot), runbook cho cảnh báo | 8, 9 |
| 10 | Vận hành | Secrets trong `.env`, n8n chạy Docker, mọi thứ export/commit vào repo | 3, 10 |

## 4. Kế hoạch 5 ngày (tuần 11)

### Ngày 1 — Khung dự án + chatbot mục tiêu (2h)

- Tạo cấu trúc `capstone/`: `bot/`, `eval/`, `db/`, `n8n/`, `docs/`. Viết README khung trước (mục tiêu, kiến trúc) — viết tài liệu trước giúp nghĩ rõ.
- Dựng lại RAG bot từ tuần 7 thành dạng gọn: `bot/app.py` expose 1 endpoint POST `/chat` (Flask ~30 dòng) nhận `{"question": ...}` trả `{"answer": ...}`. Viết lại 5 tài liệu chính sách cho chỉn chu.
- Smoke test: gọi bằng `requests`, nhận câu trả lời hợp lý.

### Ngày 2 — Golden dataset 100+ case (2h)

- Mở rộng dataset tuần 6 từ 40 lên ≥ 100 case: dùng LLM **hỗ trợ sinh nháp** câu hỏi theo từng nhóm rồi **tự tay duyệt và sửa từng case** (ground truth phải do người chốt — nguyên tắc tuần 6).
- Cân đối 4 nhóm, mỗi case đủ field: `id, group, question, expected_behavior, reference_answer, source_doc`.
- Commit với tag version `dataset-v1`.

### Ngày 3 — Eval harness hoàn chỉnh + database (2h)

- Nâng cấp harness tuần 7: đọc config từ file (model nào, ngưỡng nào), ghi kết quả vào Supabase thay vì file — bảng `eval_runs(run_id, started_at, bot_version, dataset_version, pass_rate, avg_score)` và `eval_results(run_id, case_id, answer, rule_pass, judge_scores, faithful, verdict)`.
- Thêm data quality check tuần 8 cho chính bảng kết quả (không có run nào thiếu case, điểm trong miền hợp lệ).
- Chạy full lần đầu → đây là **baseline**.

### Ngày 4 — n8n giám sát + cảnh báo (2h)

- Workflow 1: Schedule hằng ngày → gọi webhook kích hoạt eval (bọc harness bằng endpoint `/run-eval` hoặc n8n Execute Command) → đợi xong → query Supabase lấy pass-rate mới nhất → so baseline → lệch > 5 điểm % thì Telegram kèm 5 case fail tiêu biểu.
- Workflow 2: sáng thứ Hai tổng hợp các run trong tuần thành báo cáo gửi email/Telegram.
- Kiểm tra cả đường lỗi: eval chạy fail giữa chừng cũng phải có thông báo (error workflow tuần 9).

### Ngày 5 — Regression demo end-to-end (2h)

- Diễn tập "release": sửa system prompt của bot theo hướng có vẻ tốt hơn (ví dụ: yêu cầu trả lời chi tiết hơn) → chạy harness → phân tích: nhóm nào cải thiện, nhóm nào thụt lùi (thường nhóm "ngoài phạm vi" sẽ vỡ — bot chi tiết hơn thường từ chối kém đi) → sửa có chủ đích → chạy lại → xanh.
- Ghi toàn bộ thành `docs/regression_case_study.md` với số liệu 3 lần chạy — **đây là câu chuyện STAR đắt giá nhất của bạn khi phỏng vấn**.

## 5. Tiêu chí tự chấm chất lượng capstone

- [ ] Người lạ clone repo, đọc README, chạy được eval trong < 15 phút
- [ ] Mọi con số trong README đều tái tạo được bằng lệnh
- [ ] Không có secret nào trong Git history
- [ ] Có ít nhất 3 eval run trong database thể hiện tiến trình cải thiện
- [ ] Cảnh báo Telegram thật đã bắn ít nhất 1 lần (chụp màn hình vào README)

## 6. Câu hỏi phỏng vấn xoay quanh capstone (chuẩn bị sẵn)

1. **"Kể về dự án này."** → luyện bản 90 giây: bài toán (3 câu hỏi của sếp) → kiến trúc (bot / harness / database / giám sát) → kết quả số (pass rate cải thiện từ X% lên Y% qua 3 vòng) → điều học được.
2. **"Sao không dùng luôn công cụ có sẵn như promptfoo/LangSmith?"** → "Em đã dùng thử promptfoo (tuần 7) và hiểu nó làm gì; em tự xây để nắm bản chất từng lớp, và vì hệ thống cần ghi kết quả vào database riêng + cảnh báo qua n8n theo quy trình vận hành — phần các công cụ đóng gói không làm thay được."
3. **"Điểm yếu của hệ thống này là gì?"** → câu hỏi bẫy độ trưởng thành. Trả lời thẳng: golden dataset tự tạo chưa bằng dữ liệu người dùng thật; LLM judge có chi phí và có bias dù đã hiệu chuẩn; chưa có A/B test với người thật. Nêu luôn hướng khắc phục — thể hiện bạn biết giới hạn của chính mình.

## 7. Đưa vào CV thế nào

> *"Thiết kế và xây dựng hệ thống đánh giá & giám sát chất lượng chatbot RAG end-to-end: golden dataset 100+ case, eval harness 2 tầng (rule-based + LLM-as-judge hiệu chuẩn), kết quả lưu PostgreSQL, giám sát tự động hằng ngày qua n8n với cảnh báo Telegram; phát hiện và khắc phục regression khi thay đổi prompt, cải thiện pass rate từ X% lên Y%."*
> (Điền X, Y bằng số thật của bạn — nhà tuyển dụng sẽ hỏi, và bạn có database chứng minh.)
