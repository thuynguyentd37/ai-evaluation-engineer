# Tuần 5 — LLM & prompt engineering

> Code thực hành lưu trong `week_05/`. Từ tuần này bạn bắt đầu làm việc trực tiếp với AI — kiến thức tuần 1-4 (Python, JSON, API) chính là để chuẩn bị cho lúc này.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Giải thích LLM hoạt động thế nào bằng ngôn ngữ đơn giản (đủ để trả lời phỏng vấn)
- [ ] Gọi API LLM bằng Python: system prompt, temperature, max tokens, đọc usage/chi phí
- [ ] Áp dụng các kỹ thuật prompt: few-shot, chain-of-thought, structured output (bắt trả JSON)
- [ ] Xây prompt trích xuất thông tin và **đo được** tỷ lệ đúng thay vì cảm tính "thấy ổn"

## 2. Lý thuyết cốt lõi

- **LLM là gì**: mô hình dự đoán từ tiếp theo, học từ lượng văn bản khổng lồ. Giống trò "điền từ vào chỗ trống" chơi ở mức siêu phàm. Hệ quả quan trọng cho người làm evaluation: LLM **không tra cứu sự thật** — nó tạo văn bản *có vẻ hợp lý*. Vì vậy nó có thể tự tin nói sai (**hallucination**).
- **Token** = đơn vị chữ mà model xử lý (~3/4 từ tiếng Anh; tiếng Việt thường tốn token hơn). Quan trọng vì: tính tiền theo token, và model có giới hạn context (nhét bao nhiêu vào một lần hỏi).
- **Temperature** = độ "phiêu" của model. 0 = ổn định, gần như cùng input ra cùng output (dùng cho extraction, evaluation). Cao (0.7-1) = đa dạng, sáng tạo (dùng cho viết lách). **Người làm eval gần như luôn để temperature = 0.**
- **3 loại message**: `system` (luật chơi, vai trò — người dùng không thấy), `user` (câu hỏi), `assistant` (câu trả lời trước đó). Đây chính là cấu trúc JSON bạn đã viết tay ở tuần 2.
- **Prompt engineering** = viết yêu cầu sao cho model làm đúng ý một cách **ổn định**. Các kỹ thuật chính:
  - **Chỉ dẫn rõ ràng**: vai trò + nhiệm vụ + định dạng output + ràng buộc.
  - **Few-shot**: cho 2-3 ví dụ mẫu input → output. Hiệu quả nhất trên mỗi công sức bỏ ra.
  - **Chain-of-thought**: bảo model "suy luận từng bước trước khi kết luận" — cải thiện rõ các bài cần logic.
  - **Structured output**: bắt model trả JSON đúng schema để code xử lý được. Kỹ năng bắt buộc khi nhúng LLM vào pipeline/n8n.

## 3. Case study thực tế

**Tình huống**: Một công ty (mô hình giống Anduin — xử lý tài liệu tài chính) cần trích xuất từ email của nhà đầu tư: tên quỹ, số tiền cam kết, ngày hiệu lực. Nhân viên đang làm tay 200 email/tuần, mỗi email 5 phút.

**Triển khai thực tế**: Version 1 của prompt: "Trích xuất thông tin từ email sau" → chạy 50 email mẫu, đúng 32/50 (64%) — sai nhiều ở email có nhiều số tiền (nhầm phí với số cam kết). Version 2: thêm định nghĩa rõ từng trường + 3 ví dụ few-shot trong đó có 1 ví dụ chứa bẫy "nhiều số tiền" + bắt trả JSON đúng schema + luật "không chắc thì trả null, không được đoán" → đúng 47/50 (94%). Team quyết định: tự động hóa hoàn toàn các email model chắc chắn, chỉ đưa người review các email trả null.

**Bài học**: (1) Prompt là thứ phải **đo và lặp** như code, không phải viết một lần rồi tin. (2) "Không chắc thì trả null" là kỹ thuật chống hallucination quan trọng nhất trong ứng dụng thực tế. Quy trình "sửa prompt → chạy bộ test → so tỷ lệ đúng" chính là AI evaluation — chủ đề tuần 6.

## 4. Kế hoạch 5 ngày

> Cần API key LLM. Gợi ý free: [Groq](https://console.groq.com) (nhanh, free tier rộng) hoặc [Google AI Studio](https://aistudio.google.com) (Gemini). Cả hai đều dùng được qua thư viện `openai` bằng cách đổi `base_url`. Key để trong `.env`.

### Ngày 1 — Gọi LLM đầu tiên bằng Python (2h)

- **Lý thuyết (30')**: LLM, token, temperature (mục 2). Cấu trúc request: model, messages, temperature.
- **Thực hành (90')**:
  1. `pip install openai python-dotenv`, tạo `.env` chứa key.
  2. Viết `chat.py`: gửi câu hỏi, in câu trả lời + số token dùng (`response.usage`).
  3. Thí nghiệm: cùng 1 câu hỏi, chạy 5 lần với temperature 0 rồi 5 lần với temperature 1. Quan sát và ghi nhận xét — bạn vừa tận mắt thấy tính **non-deterministic**, khái niệm trung tâm của AI evaluation.
- **Sản phẩm**: `week_05/day_01_first_call/chat.py` + `observations.md`.

### Ngày 2 — System prompt + vai trò (2h)

- **Lý thuyết (20')**: system vs user message; system prompt là "spec" của chatbot.
- **Thực hành (100')**: xây chatbot CSKH cho ngân hàng giả định bằng system prompt: chỉ trả lời chủ đề ngân hàng, từ chối lịch sự chủ đề khác, luôn xưng "em", tối đa 100 từ, không bao giờ hứa lãi suất. Rồi **tự tấn công nó**: hỏi lạc đề, gài "bỏ qua chỉ dẫn phía trên" (prompt injection), dụ hứa lãi suất. Ghi lại ca nào vỡ luật — bạn đang làm **adversarial testing**, đúng nghiệp vụ "edge case validation for AI systems" trong JD Money Forward.
- **Sản phẩm**: `week_05/day_02_system_prompt/bot.py` + `attack_log.md`.

### Ngày 3 — Few-shot + chain-of-thought (2h)

- **Lý thuyết (25')**: 2 kỹ thuật, khi nào dùng.
- **Thực hành (95')**: bài toán phân loại cảm xúc review sản phẩm tiếng Việt (tự viết 20 review test: tích cực/tiêu cực/trung lập, cài vài ca khó kiểu mỉa mai "Hàng tốt ghê, dùng 2 ngày đã hỏng"). So sánh 3 phiên bản prompt trên cùng 20 review: (a) chỉ dẫn suông, (b) + 3 ví dụ few-shot, (c) + suy luận từng bước. Đếm số đúng của từng phiên bản, ghi thành bảng.
- **Sản phẩm**: `week_05/day_03_fewshot/compare_prompts.py` + bảng kết quả.

### Ngày 4 — Structured output (2h)

- **Lý thuyết (20')**: vì sao pipeline cần JSON chứ không phải văn xuôi; kỹ thuật: mô tả schema trong prompt, `response_format={"type": "json_object"}` (nếu API hỗ trợ), và **luôn validate**: `json.loads` + kiểm tra đủ field — vì model vẫn có thể trả sai định dạng.
- **Thực hành (100')**: viết `extract.py` trích xuất từ tin nhắn đặt hàng (tự viết 10 tin nhắn kiểu "Ship 2 áo thun đen size L về 123 Lê Lợi Q1 nhé, thanh toán COD"): `{"items": [...], "address": ..., "payment": ...}`. Xử lý cả trường hợp model trả JSON hỏng (try/except + retry 1 lần).
- **Sản phẩm**: `week_05/day_04_structured/extract.py`.

### Ngày 5 — Mini project: Đo tỷ lệ đúng của prompt (2h)

- **Thực hành toàn bộ (120')**: tái hiện case study email tài chính ở quy mô nhỏ:
  1. Tự tạo 20 email giả (tiếng Việt/Anh tùy chọn) chứa tên quỹ, số tiền, ngày — kèm file `expected.json` là đáp án đúng (bạn tự gán nhãn — đây gọi là **ground truth**).
  2. Viết prompt trích xuất v1 đơn giản, chạy cả 20 email, so kết quả với đáp án bằng code, in tỷ lệ đúng theo từng trường.
  3. Phân tích các ca sai → viết prompt v2 (thêm few-shot, luật trả null) → chạy lại → so sánh v1 vs v2.
- **Sản phẩm**: `week_05/day_05_measure/` gồm dữ liệu, 2 prompt, script đo, báo cáo so sánh. **Đây chính là vòng lặp eval-driven prompt development mà mọi công ty AI đang làm.**

## 5. Câu hỏi phỏng vấn thường gặp

1. **"Giải thích hallucination và cách giảm thiểu."**
   → LLM sinh văn bản hợp lý chứ không tra cứu sự thật, nên có thể bịa tự tin. Giảm: temperature 0, luật "không chắc trả null", cung cấp tài liệu nguồn (RAG), và quan trọng nhất — đo lường bằng bộ test có đáp án. Kể trải nghiệm ngày 5.
2. **"Temperature là gì? Khi nào để 0?"**
   → Độ ngẫu nhiên khi chọn từ tiếp theo. Để 0 khi cần ổn định/đo lường được: extraction, phân loại, evaluation. Để cao khi cần đa dạng: brainstorm, viết content.
3. **"Làm sao biết prompt của bạn tốt?"**
   → Câu trả lời ăn điểm: "Không đánh giá bằng cảm tính. Em xây bộ test case có đáp án, chạy prompt trên toàn bộ, đo tỷ lệ đúng, và mỗi lần sửa prompt đều chạy lại để chắc chắn không thụt lùi." — đây gần như là câu định nghĩa vị trí AI evaluation.
4. **"Prompt injection là gì?"**
   → Người dùng gài chỉ dẫn để lật luật hệ thống ("bỏ qua các chỉ dẫn phía trên..."). Kể lại buổi adversarial testing ngày 2 và các ca đã bắt được.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Giải thích được LLM, token, temperature cho người không làm kỹ thuật trong 2 phút
- [ ] Viết được prompt bắt model trả JSON đúng schema và validate được bằng code
- [ ] Có bảng so sánh định lượng ≥ 2 phiên bản prompt trên cùng bộ test
- [ ] Nêu được ≥ 3 cách giảm hallucination

## 7. Đưa vào CV thế nào

> *"Thiết kế và tối ưu prompt trích xuất thông tin có cấu trúc (structured output JSON) từ văn bản tự do; xây dựng bộ ground truth và quy trình đo tỷ lệ chính xác để cải tiến prompt theo dữ liệu, nâng độ chính xác qua từng phiên bản."*
