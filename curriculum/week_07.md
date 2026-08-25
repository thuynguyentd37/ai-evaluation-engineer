# Tuần 7 — AI evaluation nâng cao: LLM-as-judge, RAG eval, regression

> Code thực hành lưu trong `week_07/`. Tuần 6 bạn chấm tay; tuần này bạn để máy chấm — vì không ai chấm tay nổi 1.000 output mỗi ngày. Đây là kỹ năng phân biệt ứng viên "biết khái niệm" với ứng viên "làm được việc".

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Dùng LLM chấm điểm output của LLM khác (LLM-as-judge) và biết các bẫy của phương pháp này
- [ ] So sánh 2 model/prompt bằng pairwise comparison
- [ ] Hiểu RAG là gì và đánh giá được RAG theo faithfulness/relevance
- [ ] Xây eval harness: chạy 1 lệnh → toàn bộ test chạy → ra báo cáo — dùng lại được mỗi khi đổi prompt/model (regression testing)

## 2. Lý thuyết cốt lõi

### LLM-as-judge

= dùng một LLM (thường là model mạnh) chấm điểm output theo rubric bạn viết trong prompt. Vì sao khả thi: **chấm bài dễ hơn làm bài** — như giáo viên chấm được bài văn dù không viết lại được.

Các bẫy phải biết (hay bị hỏi phỏng vấn):

- **Position bias**: khi so sánh A vs B, judge có xu hướng thích đáp án đứng trước → phải chạy 2 lần đảo vị trí.
- **Verbosity bias**: thích câu trả lời dài hơn dù không đúng hơn → ghi rõ trong rubric "dài dòng không được cộng điểm".
- **Self-preference**: model chấm output của chính họ hàng cao hơn → nếu được, dùng judge khác họ model được chấm.
- **Nguyên tắc vàng**: LLM judge phải được **hiệu chuẩn** — chấm thử trên tập bạn đã chấm tay (tuần 6), đo độ khớp. Judge lệch người quá nhiều thì sửa prompt judge trước khi tin nó.

### Pairwise comparison

Thay vì chấm điểm tuyệt đối (khó), hỏi judge câu dễ hơn: "A hay B tốt hơn?". Dùng khi so 2 prompt, 2 model, trước/sau thay đổi. Kết quả: win rate (A thắng x%, hòa y%, thua z%).

### RAG và cách đánh giá

**RAG (Retrieval-Augmented Generation)** = trước khi trả lời, hệ thống **tìm** tài liệu liên quan trong kho của công ty rồi đưa vào prompt để model trả lời **dựa trên tài liệu đó**. Đây là kiến trúc phổ biến nhất của chatbot doanh nghiệp (chatbot nội bộ, CSKH, tra cứu chính sách).

RAG có 2 khâu → phải đo tách nhau, vì lỗi khâu nào cách sửa khác nhau:

| Khâu | Câu hỏi đánh giá | Metric |
|---|---|---|
| Retrieval (tìm) | Tài liệu lấy về có chứa thông tin cần không? | context relevance / hit rate |
| Generation (trả lời) | Câu trả lời có bám đúng tài liệu không, hay bịa thêm? | **faithfulness** (groundedness) |
| Cả hệ | Câu trả lời có đáp ứng câu hỏi không? | answer relevance |

Faithfulness là metric quan trọng nhất với doanh nghiệp: mọi ý trong câu trả lời phải truy được về tài liệu nguồn. Trả lời "đúng sự thật ngoài đời" nhưng không có trong tài liệu vẫn tính là không faithful — vì hệ thống không được phép tự bịa.

### Eval harness & regression testing

Eval harness = bộ khung chạy đánh giá tự động: nạp golden dataset → gọi hệ thống AI → chấm (rule-based + LLM judge) → xuất báo cáo + con số tổng. Chạy lại mỗi khi: đổi prompt, đổi model, model provider nâng version ngầm. So kết quả với lần trước = **regression testing cho AI** — nội dung nguyên văn trong JD Money Forward: *"Build automation frameworks to test AI output regression"*.

## 3. Case study thực tế

**Tình huống**: Một công ty SaaS có chatbot support chạy ổn trên GPT-4o-mini. Provider thông báo model cũ sắp ngừng, cần chuyển sang model mới trong 2 tuần. Câu hỏi CTO đặt cho team: "Chuyển xong, làm sao chứng minh chatbot không tệ đi?"

**Cách làm thực tế**: Team eval chạy harness trên golden dataset 300 câu với cả 2 model: rule-based check (format, từ cấm, độ dài) + LLM judge chấm rubric + pairwise comparison 2 chiều (đảo vị trí chống position bias). Kết quả: model mới thắng 61% pairwise, điểm faithfulness tăng, nhưng **nhóm câu hỏi về giá bị thụt lùi** — model mới hay làm tròn số sai. Fix: thêm luật vào prompt yêu cầu giữ nguyên con số từ tài liệu, chạy lại harness, nhóm giá phục hồi. Migration được duyệt kèm báo cáo số liệu.

**Bài học**: Không có harness thì câu trả lời cho CTO chỉ là "bọn em thấy có vẻ ổn" — và không ai dám release. Có harness, câu trả lời là một bảng số. Đó là khác biệt của người làm AI evaluation chuyên nghiệp.

## 4. Kế hoạch 5 ngày

### Ngày 1 — LLM judge đầu tiên + hiệu chuẩn (2h)

- **Lý thuyết (30')**: LLM-as-judge, 3 bias, hiệu chuẩn với điểm người (mục 2).
- **Thực hành (90')**:
  1. Viết prompt judge: nhận `question + answer + rubric` (rubric tuần 6), trả JSON `{"score": 1-5, "reason": "..."}` cho từng tiêu chí (dùng kỹ năng structured output tuần 5).
  2. Cho judge chấm lại 15 câu bạn đã chấm tay ở tuần 6 ngày 3. So sánh: judge lệch bạn bao nhiêu điểm trung bình? Lệch nhiều ở tiêu chí nào?
  3. Sửa prompt judge (thêm ví dụ chấm mẫu — few-shot) đến khi độ khớp chấp nhận được.
- **Sản phẩm**: `week_07/day_01_judge/judge.py` + `calibration.md` (bảng khớp người-máy trước/sau).

### Ngày 2 — Pairwise comparison (2h)

- **Lý thuyết (20')**: pairwise, win rate, đảo vị trí chống position bias.
- **Thực hành (100')**: lấy 2 phiên bản system prompt của chatbot ngân hàng (bản đầu và bản đã sửa cuối tuần 6). Với 20 câu từ golden dataset: sinh câu trả lời từ cả 2 bản → judge so sánh A vs B → chạy lượt 2 đảo vị trí → chỉ tính "thắng" khi thắng cả 2 chiều. Xuất bảng win/tie/loss và kết luận bản nào tốt hơn, ở nhóm câu nào.
- **Sản phẩm**: `week_07/day_02_pairwise/pairwise.py` + kết quả.

### Ngày 3 — RAG mini + đo faithfulness (2h)

- **Lý thuyết (25')**: RAG, 3 metric (mục 2).
- **Thực hành (95')**:
  1. Xây RAG "thu nhỏ" không cần vector database: tạo 5 file text chính sách ngân hàng giả định (phí thẻ, lãi suất tiết kiệm, đổi trả, bảo mật, khiếu nại — mỗi file ~200 từ). Prompt = system + **toàn bộ 5 tài liệu** + câu hỏi, kèm luật "chỉ trả lời từ tài liệu, không có thì nói không tìm thấy".
  2. Viết judge đo faithfulness: nhận `answer + documents`, kiểm tra từng ý trong answer có căn cứ trong tài liệu không, trả `{"faithful": true/false, "unsupported_claims": [...]}`.
  3. Test với 10 câu trong tài liệu + 5 câu ngoài tài liệu (bẫy Air Canada). Đo tỷ lệ faithful.
- **Sản phẩm**: `week_07/day_03_rag/` gồm tài liệu, bot RAG, judge faithfulness.

### Ngày 4 — Lắp ráp eval harness (2h)

- **Thực hành gần như toàn bộ (110')**: viết `run_eval.py` gom mọi mảnh đã có thành 1 pipeline:
  1. Nạp golden dataset (mở rộng lên ~50 câu nếu kịp).
  2. Gọi chatbot cho từng câu (có retry khi lỗi mạng/429 — kỹ năng tuần 4).
  3. Chấm 2 lớp: rule-based (từ tuần 1: rỗng, từ cấm, độ dài) chạy trước vì rẻ; LLM judge chạy sau cho các câu qua được lớp 1.
  4. Xuất `results.json` (chi tiết từng case) + `summary.md` (pass rate theo nhóm, điểm trung bình theo tiêu chí, danh sách case fail kèm lý do).
   Cấu trúc code tách bạch: `dataset.py`, `target.py` (bot), `scorers.py`, `report.py` — nhà tuyển dụng sẽ đọc code này.
- **Sản phẩm**: `week_07/day_04_harness/` — chạy 1 lệnh ra báo cáo.

### Ngày 5 — Regression testing + thử promptfoo (2h)

- **Thực hành toàn bộ (120')**:
  1. Dùng harness làm regression: đổi model (hoặc đổi temperature/prompt), chạy lại, viết `regression_report.md` so sánh 2 lần chạy — nhóm nào cải thiện, nhóm nào thụt lùi.
  2. Làm quen 1 công cụ công nghiệp để nói chuyện phỏng vấn: cài [promptfoo](https://promptfoo.dev) (`npx promptfoo@latest init`), khai báo 5-10 test case trong file YAML, chạy `promptfoo eval` và xem giao diện kết quả. Ghi nhận xét: promptfoo cho không những gì bạn đã tự xây tay? (Trả lời được câu này = bạn thực sự hiểu bản chất công cụ.)
- **Sản phẩm**: `week_07/day_05_regression/regression_report.md` + thư mục promptfoo.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"LLM-as-judge là gì? Có tin được không?"**
   → Giải thích khái niệm + trả lời phần "tin được không" bằng quy trình hiệu chuẩn: chấm thử trên tập người đã chấm, đo độ khớp, sửa prompt judge đến khi khớp. Nêu 3 bias và cách chống. Đây là câu phân loại ứng viên — người chỉ đọc lý thuyết sẽ không nói được phần hiệu chuẩn.
2. **"Faithfulness khác accuracy thế nào trong RAG?"**
   → Accuracy = đúng so với sự thật; faithfulness = bám đúng tài liệu nguồn. Một câu trả lời có thể đúng sự thật nhưng không faithful (model tự biết, không lấy từ tài liệu) — vẫn là rủi ro vì không kiểm soát được. Kể bẫy "câu hỏi ngoài tài liệu" ngày 3.
3. **"Khi nâng cấp model, bạn đảm bảo chất lượng thế nào?"**
   → Kể quy trình case study: harness + golden dataset + pairwise 2 chiều + soi theo nhóm để bắt thụt lùi cục bộ + fix + chạy lại. Có số liệu mới cho release.
4. **"Rule-based check và LLM judge, dùng cái nào?"**
   → Cả hai, theo tầng: rule-based chạy trước (rẻ, nhanh, ổn định — bắt lỗi format, từ cấm), LLM judge cho phần cần hiểu ngữ nghĩa. Tiết kiệm chi phí và dễ debug.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Judge của bạn đã được hiệu chuẩn với điểm chấm tay và có số liệu độ khớp
- [ ] Nêu được 3 bias của LLM judge + cách chống từng cái
- [ ] `run_eval.py` chạy 1 lệnh ra báo cáo hoàn chỉnh, code tách module rõ ràng
- [ ] Có 1 regression report so sánh 2 cấu hình với kết luận rõ ràng

## 7. Đưa vào CV thế nào

> *"Xây dựng eval harness tự động cho chatbot: chấm 2 tầng (rule-based + LLM-as-judge đã hiệu chuẩn với đánh giá của người), đo faithfulness cho RAG, chạy regression testing khi thay đổi prompt/model, xuất báo cáo pass-rate theo nhóm test case."*
