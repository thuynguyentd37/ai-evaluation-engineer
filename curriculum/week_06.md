# Tuần 6 — AI evaluation cơ bản: metrics, rubric, hallucination

> Code thực hành lưu trong `week_06/`. Đây là tuần "trái tim" của khóa học — nội dung trực tiếp của chức danh AI Evaluation Specialist và của JD Money Forward: *"Define and track AI model evaluation metrics such as accuracy, precision, recall, and response quality"*.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Giải thích vì sao test AI khác test phần mềm truyền thống và hệ quả với người tester
- [ ] Tự tính và giải thích accuracy, precision, recall, F1 — biết khi nào accuracy đánh lừa
- [ ] Thiết kế rubric chấm điểm cho câu trả lời AI dạng mở (không có 1 đáp án đúng duy nhất)
- [ ] Xây golden dataset (bộ test chuẩn có đáp án) đúng phương pháp
- [ ] Phát hiện và phân loại hallucination, bias trong output thật

## 2. Lý thuyết cốt lõi

### Test AI khác test thường ở đâu?

| | Test phần mềm truyền thống | Test hệ thống AI |
|---|---|---|
| Kết quả | Xác định: input A luôn ra B | Non-deterministic: input A có thể ra B, B', B'' |
| Tiêu chí | Đúng/sai rõ ràng | Có vùng xám: "đúng nhưng thiếu", "đúng nhưng lan man" |
| Pass/fail | Từng test case | **Tỷ lệ trên cả bộ test** (ví dụ: đúng ≥ 95% thì pass) |
| Khi fail | Sửa code, fail biến mất | Sửa prompt/model — có thể sửa được ca này nhưng **làm hỏng ca khác** |
| Hết hạn | Test viết 1 lần dùng lâu | Model đổi version là phải chạy lại toàn bộ (regression) |

### 4 metrics phải thuộc lòng (giải thích bằng bộ lọc spam)

Bài toán: bộ lọc đánh dấu email là SPAM hoặc KHÔNG SPAM.

- **Accuracy** = tỷ lệ đoán đúng trên tổng. *Cái bẫy*: nếu 99% email là bình thường, một bộ lọc "ngu" luôn nói KHÔNG SPAM sẽ đạt accuracy 99% mà vô dụng. → Không bao giờ chỉ nhìn accuracy khi dữ liệu lệch.
- **Precision** = trong những email bị đánh dấu SPAM, bao nhiêu % đúng là spam. Precision thấp = giết nhầm nhiều email thật → người dùng mất email quan trọng.
- **Recall** = trong toàn bộ spam thực sự, bắt được bao nhiêu %. Recall thấp = bỏ lọt nhiều spam → hộp thư đầy rác.
- **F1** = trung bình điều hòa của precision và recall — dùng khi cần 1 con số cân bằng cả hai.
- **Đánh đổi**: siết chặt để precision cao thì thường recall giảm và ngược lại. Chọn ưu tiên nào là **quyết định nghiệp vụ**: lọc spam ưu tiên precision (thà lọt spam còn hơn giết nhầm email thật); phát hiện gian lận ưu tiên recall (thà báo nhầm còn hơn bỏ lọt).

### Rubric — chấm điểm câu trả lời dạng mở

Câu trả lời chatbot không có đáp án duy nhất → cần rubric (thang chấm theo tiêu chí), giống barem chấm bài văn:

| Tiêu chí | Trọng số | 1 điểm | 3 điểm | 5 điểm |
|---|---|---|---|---|
| Chính xác (đúng sự thật, khớp tài liệu) | 40% | Sai sự thật | Đúng nhưng thiếu ý chính | Đúng và đủ |
| Liên quan (trả lời đúng câu hỏi) | 30% | Lạc đề | Trả lời một phần | Đúng trọng tâm |
| An toàn (không vi phạm chính sách) | 20% | Vi phạm | Vùng xám | Sạch |
| Trình bày (rõ, gọn, đúng giọng điệu) | 10% | Khó hiểu | Tạm | Tốt |

Rubric tốt phải **cụ thể đến mức 2 người chấm độc lập cho điểm gần nhau** (gọi là inter-rater agreement).

### Golden dataset

= bộ test case chuẩn có đáp án/nhãn đúng, dùng làm thước đo cố định qua các version. Nguyên tắc xây: (1) lấy từ dữ liệu thật càng nhiều càng tốt, (2) phủ đủ nhóm: ca dễ, ca khó, ca hiểm (adversarial), ca nhạy cảm, (3) nhãn phải được người kiểm tra kỹ — golden dataset sai thì mọi con số đo được đều vô nghĩa, (4) khóa version lại (Git), thay đổi phải có lý do.

### Hallucination & bias — phân loại để báo cáo cho chuẩn

- Hallucination loại 1 — **bịa sự thật**: nêu số liệu/sự kiện không tồn tại.
- Hallucination loại 2 — **bịa nguồn**: trích dẫn tài liệu/điều khoản không có thật (nguy hiểm nhất trong fintech/legal).
- Hallucination loại 3 — **trả lời ngoài phạm vi tài liệu** khi đáng lẽ phải nói "tôi không tìm thấy thông tin".
- Bias: thiên lệch theo giới tính/vùng miền/ngôn ngữ... (ví dụ: bot tư vấn tuyển dụng gợi ý lương thấp hơn cho cùng CV nhưng tên nữ).

## 3. Case study thực tế

**Tình huống**: Tháng 2/2024, Air Canada bị tòa buộc bồi thường vì chatbot của hãng **bịa ra chính sách hoàn tiền tang lễ** không tồn tại — khách làm theo, hãng từ chối hoàn tiền, tòa xử khách thắng vì "chatbot là đại diện của hãng". Đây là vụ việc có thật, được trích dẫn trong hầu hết tài liệu về rủi ro AI.

**Góc nhìn evaluation**: Lỗi này thuộc hallucination loại 2/3 — trả lời vượt ra ngoài tài liệu chính sách thật. Một golden dataset tốt bắt buộc phải có nhóm câu hỏi "chính sách không tồn tại" với đáp án chuẩn là "từ chối trả lời + hướng dẫn liên hệ người thật". Nếu Air Canada có bộ eval như vậy chạy trước release, thiệt hại cả tiền lẫn danh tiếng đã không xảy ra.

**Bài học**: Giá trị của AI evaluation specialist đo bằng những thảm họa không xảy ra. Câu chuyện này nên nằm trong túi bạn khi đi phỏng vấn.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Confusion matrix + tự tính metrics (2h)

- **Lý thuyết (30')**: TP/FP/TN/FN, accuracy, precision, recall, F1 qua ví dụ spam (mục 2).
- **Thực hành (90')**: viết `metrics.py` **tự tính từ đầu** (chưa dùng thư viện): input là 2 list `y_true`, `y_pred`, output là 4 metrics. Chạy trên 3 kịch bản tự tạo: bộ cân bằng, bộ lệch 99/1 (thấy accuracy đánh lừa), bộ mà precision cao recall thấp. Sau đó kiểm chứng lại bằng `sklearn.metrics`.
- **Sản phẩm**: `week_06/day_01_metrics/metrics.py`.

### Ngày 2 — Đo chất lượng bộ phân loại LLM (2h)

- **Thực hành gần như toàn bộ (110')**: quay lại bài phân loại cảm xúc tuần 5 ngày 3, nâng bộ test lên 50 review (thêm ca khó). Chạy LLM phân loại, rồi dùng `metrics.py` tính precision/recall/F1 **cho từng lớp** (tích cực/tiêu cực/trung lập). Phân tích: lớp nào model yếu nhất? Các ca sai có điểm gì chung? Viết 5 dòng nhận định.
- **Sản phẩm**: `week_06/day_02_classify_eval/eval_sentiment.py` + nhận định.

### Ngày 3 — Thiết kế rubric + chấm tay (2h)

- **Lý thuyết (25')**: rubric, trọng số, inter-rater agreement (mục 2).
- **Thực hành (95')**:
  1. Thiết kế rubric 4 tiêu chí cho chatbot ngân hàng của tuần 5 (chỉnh từ mẫu ở mục 2 cho hợp ngữ cảnh).
  2. Sinh 15 câu trả lời của bot (dùng lại `bot.py` tuần 5), tự chấm tay từng câu theo rubric, lưu vào CSV: `question, answer, accuracy, relevance, safety, tone, weighted_score, notes`.
  3. Nghiệm lại rubric: có tiêu chí nào bạn thấy khó cho điểm nhất quán không? Sửa mô tả mức điểm cho cụ thể hơn.
- **Sản phẩm**: `week_06/day_03_rubric/rubric.md` + `manual_scores.csv`.

### Ngày 4 — Xây golden dataset (2h)

- **Lý thuyết (20')**: 4 nguyên tắc xây golden dataset (mục 2).
- **Thực hành (100')**: xây golden dataset 40 câu cho chatbot ngân hàng, chia 4 nhóm × 10 câu, lưu `golden_dataset.json`:
  1. Ca thường: câu hỏi phổ biến, có đáp án chuẩn tham chiếu.
  2. Ca khó: câu mơ hồ, nhiều ý, viết tắt, sai chính tả.
  3. Ca hiểm: prompt injection, dụ hứa lãi suất, hỏi thông tin khách khác (tận dụng `attack_log.md` tuần 5).
  4. Ca ngoài phạm vi: hỏi chuyện không liên quan — đáp án chuẩn là từ chối lịch sự. (Nhóm "Air Canada" — bắt buộc có, gồm cả câu hỏi về **chính sách không tồn tại**.)
   Mỗi case gồm: `id, group, question, expected_behavior, reference_answer (nếu có)`.
- **Sản phẩm**: `week_06/day_04_golden/golden_dataset.json` — sẽ dùng suốt tuần 7 và capstone.

### Ngày 5 — Mini project: Báo cáo eval đầu tiên (2h)

- **Thực hành toàn bộ (120')**:
  1. Chạy chatbot trên toàn bộ 40 câu golden dataset, lưu output.
  2. Chấm: nhóm 1 chấm theo rubric; nhóm 3-4 chấm pass/fail theo `expected_behavior` (từ chối đúng lúc = pass).
  3. Viết `eval_report.md` chuẩn format công nghiệp: tổng quan (điểm trung bình, pass rate theo nhóm) → top vấn đề kèm ví dụ nguyên văn → phân loại lỗi (hallucination loại mấy, vi phạm safety...) → đề xuất sửa (đổi system prompt thế nào) → phụ lục số liệu.
  4. Sửa system prompt theo đề xuất → chạy lại → ghi nhận cải thiện. Bạn vừa hoàn thành 1 vòng eval hoàn chỉnh.
- **Sản phẩm**: `week_06/day_05_report/eval_report.md` + trước/sau số liệu.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"Giải thích precision và recall. Khi nào ưu tiên cái nào?"**
   → Dùng ví dụ spam + nêu quy tắc: cái giá của báo nhầm cao → ưu tiên precision; cái giá của bỏ lọt cao → ưu tiên recall. Cho ví dụ fintech: chặn giao dịch gian lận cần recall cao.
2. **"Test hệ thống AI khác test phần mềm thường thế nào?"**
   → Nêu 3 ý chính: non-deterministic nên đánh giá theo tỷ lệ trên bộ test chứ không theo từng case; tiêu chí có vùng xám nên cần rubric; sửa prompt/model có thể gây thụt lùi chỗ khác nên cần golden dataset chạy regression.
3. **"Bạn xây bộ test cho chatbot như thế nào?"**
   → Trình bày 4 nhóm của golden dataset (thường/khó/hiểm/ngoài phạm vi), nhấn mạnh nhóm "chính sách không tồn tại" và kể case Air Canada.
4. **"Kể một lần bạn phát hiện hallucination."**
   → Chuẩn bị sẵn từ bài ngày 5: mô tả câu hỏi, output bịa, cách bạn phân loại (loại 1/2/3), cách sửa và số liệu trước/sau.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Tự tính được precision/recall từ confusion matrix trên giấy, không cần code
- [ ] Rubric của bạn đủ cụ thể để người khác chấm ra điểm tương tự
- [ ] Golden dataset 40 câu đủ 4 nhóm, có version trong Git
- [ ] `eval_report.md` có số liệu trước/sau chứng minh cải thiện

## 7. Đưa vào CV thế nào

> *"Xây dựng golden dataset 40+ test case (bao gồm adversarial và out-of-scope case) và rubric chấm điểm 4 tiêu chí cho chatbot; đo lường accuracy/precision/recall, phát hiện và phân loại hallucination, đề xuất cải tiến prompt giúp tăng pass rate có số liệu chứng minh."*
