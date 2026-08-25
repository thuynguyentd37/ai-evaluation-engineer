# Tuần 12 — Hoàn thiện portfolio + CV + phỏng vấn STAR

> Tuần cuối không học kỹ năng mới — tuần này **đóng gói 11 tuần thành thứ nhà tuyển dụng nhìn thấy được**: repo portfolio, CV, và bộ câu trả lời phỏng vấn đã luyện.

## 1. Mục tiêu học tập

Sau tuần này, bạn có:

- [ ] Repo capstone đạt chuẩn portfolio: README có ảnh, số liệu, hướng dẫn chạy
- [ ] 2 bản CV tối ưu cho 2 hướng: AI QA/Evaluation và AI Automation
- [ ] 20 câu trả lời phỏng vấn theo mô hình STAR, đã luyện nói thành tiếng
- [ ] Kế hoạch ứng tuyển cụ thể: danh sách công ty, thứ tự nộp, cách theo dõi

## 2. Lý thuyết cốt lõi

### Mô hình STAR

Cách kể kinh nghiệm khiến người nghe tin: **S**ituation (bối cảnh, 1-2 câu) → **T**ask (nhiệm vụ của *bạn*) → **A**ction (bạn đã làm gì — phần dài nhất, nói "em", không nói "team") → **R**esult (kết quả **có số**). Người phỏng vấn nghe STAR sẽ tin vì có chi tiết; nghe "em có kinh nghiệm về X" sẽ không tin vì ai cũng nói được.

**Điều chỉnh cho người chuyển nghề**: kinh nghiệm từ dự án học tập **được tính**, miễn kể trung thực. Đừng nói dối nó là dự án công ty; hãy nói "trong dự án cá nhân mô phỏng theo quy trình công nghiệp, em đã..." — rồi đi thẳng vào chi tiết kỹ thuật. Chi tiết thật + số thật + repo công khai = đáng tin hơn kinh nghiệm công ty kể mơ hồ.

### Nguyên tắc CV cho người chuyển từ manual tester

1. **Định vị là cộng, không phải trừ**: manual testing không phải quá khứ cần giấu — đó là nền tảng "con mắt tìm lỗi" mà dân code thuần không có. Câu chuyện của bạn: *"Tester có tư duy phá hoại có hệ thống + nay có công cụ Python/SQL/AI để phá ở quy mô máy"*.
2. **Mỗi bullet = hành động + công cụ + con số**: xem mục "Đưa vào CV thế nào" ở cuối mỗi tuần 1-11 — đó chính là kho bullet của bạn.
3. **Đo ni theo từng JD**: JD nhắc "hallucination" thì bullet hallucination lên đầu; JD nhắc n8n thì kinh nghiệm n8n lên đầu. Một CV chung chung gửi 50 nơi thua một CV chỉnh 30 phút cho đúng 1 nơi.
4. **Link GitHub đặt ngay dưới tên**, và pin repo capstone lên profile.

## 3. Case study thực tế

**Tình huống**: Hai ứng viên cùng ứng tuyển vị trí AI QA, cùng xuất phát manual tester 3 năm, cùng học một khóa AI evaluation.

- Ứng viên A ghi CV: *"Có kiến thức về AI testing, prompt engineering, Python, SQL, n8n. Đã hoàn thành khóa học AI Evaluation."* Phỏng vấn hỏi sâu: trả lời đúng khái niệm nhưng chung chung.
- Ứng viên B ghi: *"Xây hệ thống eval chatbot RAG: golden dataset 100 case, LLM-as-judge hiệu chuẩn đạt độ khớp 87% với người chấm, phát hiện regression làm nhóm out-of-scope giảm 22 điểm % khi đổi prompt — repo: github.com/..."*. Phỏng vấn hỏi sâu: kể được vì sao judge lệch ở đâu, sửa thế nào, kèm số.

Cùng kiến thức, B nhận offer. **Khác biệt không nằm ở học gì mà ở bằng chứng cụ thể + con số + khả năng kể chuyện có cấu trúc.** Tuần này biến bạn thành ứng viên B.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Hoàn thiện repo capstone (2h)

- Viết lại `capstone/README.md` chuẩn portfolio theo bố cục: 1 câu mô tả dự án → ảnh kiến trúc (dùng sơ đồ tuần 11) → screenshot cảnh báo Telegram và bảng kết quả → bảng số liệu 3 vòng cải thiện → Quick start (chạy được trong 15 phút) → cấu trúc thư mục → hạn chế & hướng phát triển (mục này khiến bạn trông trưởng thành).
- Dọn repo: xóa file rác, kiểm tra không lộ secret trong Git history, chuẩn hóa tên file, pin repo lên GitHub profile, viết mô tả repo + topics (`ai-evaluation`, `llm`, `n8n`, `data-quality`).

### Ngày 2 — Viết 2 bản CV (2h)

- Gom toàn bộ bullet "Đưa vào CV thế nào" của tuần 1-11 vào một file kho.
- **CV hướng AI QA/Evaluation** (kiểu Money Forward): dẫn đầu bằng capstone + tuần 6-8 (metrics, hallucination, golden dataset, data quality, pipeline testing); kinh nghiệm manual testing viết lại theo góc "thiết kế test có hệ thống, phân tích rủi ro".
- **CV hướng AI Automation** (kiểu Anduin/fram^): dẫn đầu bằng tuần 9-10 (n8n, agent, webhook, Supabase, Docker) + capstone nhấn phần giám sát tự động; manual testing viết theo góc "hiểu quy trình nghiệp vụ, tài liệu hóa".
- Mục Skills ghi đúng ngôn ngữ JD: Python, SQL (PostgreSQL/Supabase), REST API/webhook/JSON, LLM evaluation (rubric, LLM-as-judge, faithfulness), n8n, Docker, Git, pytest.
- Nhờ AI review chéo: dán JD thật + CV của bạn, hỏi "nếu là hiring manager, anh loại CV này vì lý do gì?" — sửa theo.

### Ngày 3 — Viết 20 câu trả lời STAR (2h)

Viết ra giấy (không chỉ nghĩ trong đầu) câu trả lời STAR cho 20 câu, chia 4 nhóm:

- **Chuyển nghề (4 câu)**: Vì sao rời manual testing? Điểm mạnh tester mang sang AI QA? Khó khăn lớn nhất khi học code? Sao chúng tôi nên chọn bạn thay vì fresher IT?
- **Kỹ thuật evaluation (6 câu)**: gom các câu hỏi phỏng vấn của tuần 5-7 — hallucination, precision/recall, LLM-as-judge và hiệu chuẩn, golden dataset, faithfulness, test AI khác test thường.
- **Kỹ thuật data & automation (6 câu)**: gom từ tuần 2-4, 8-10 — phân tích log, data validation 5 lớp, pipeline lỗi im lặng, n8n vs code, test agent, Docker.
- **Câu chuyện dự án (4 câu)**: bản kể capstone 90 giây; câu chuyện regression (tuần 11 ngày 5); một lần bạn sai và học được gì; điểm yếu của hệ thống bạn xây.

Mỗi câu: viết STAR 4-6 dòng, **có ít nhất 1 con số thật** từ các bài đã làm.

### Ngày 4 — Luyện nói + mock interview (2h)

- Nói thành tiếng từng câu STAR, thu âm bằng điện thoại, nghe lại — nghe lần đầu sẽ khó chịu, đó là dấu hiệu đang tiến bộ. Sửa các câu vòng vo quá 90 giây.
- Mock interview với AI: dán JD Money Forward vào chatbot, yêu cầu "đóng vai người phỏng vấn khó tính cho JD này, hỏi tôi từng câu một, đào sâu khi tôi trả lời chung chung". Làm 2 vòng: 1 vòng evaluation, 1 vòng automation.
- Chuẩn bị 5 câu hỏi ngược để hỏi nhà tuyển dụng (thể hiện đẳng cấp): "Team đang đo chất lượng AI output bằng cách nào?", "Golden dataset của team ai duy trì?", "Quy trình release một thay đổi prompt ra sao?"...

### Ngày 5 — Kế hoạch ứng tuyển + tổng kết (2h)

- Lập bảng theo dõi ứng tuyển (Sheets): công ty, vị trí, JD link, bản CV dùng, ngày nộp, trạng thái, ghi chú phỏng vấn. Bắt đầu với 4 JD gốc của khóa + 10 vị trí tương tự trên LinkedIn/TopCV (từ khóa: AI QA, AI Evaluation, LLM QA, Data Quality, AI Automation, n8n).
- Cập nhật LinkedIn: headline ("QA Engineer → AI Evaluation | Python, SQL, LLM-as-judge, n8n"), phần About kể câu chuyện chuyển nghề 5 dòng, kinh nghiệm thêm mục dự án capstone kèm link.
- Nộp 3 đơn đầu tiên ngay hôm nay — đừng đợi "sẵn sàng hơn". Phỏng vấn sớm là dữ liệu: mỗi buổi ghi lại câu bị hỏi khó vào bảng theo dõi, cập nhật câu trả lời STAR. Bạn là người làm evaluation — hãy evaluate chính quy trình xin việc của mình và cải thiện theo vòng lặp, đúng như đã làm với prompt suốt 12 tuần.

## 5. Ngân hàng câu STAR mẫu (để đối chiếu format)

**Câu hỏi**: "Kể một lần bạn phát hiện vấn đề chất lượng nghiêm trọng."

> **S**: Trong dự án hệ thống eval chatbot ngân hàng em xây theo quy trình công nghiệp, có vòng em cập nhật prompt để câu trả lời chi tiết hơn.
> **T**: Nhiệm vụ của em là xác nhận bản prompt mới đủ an toàn để "release".
> **A**: Em chạy regression bằng eval harness tự xây trên golden dataset 100 case chia 4 nhóm. Tổng điểm tăng nhẹ, nhưng em không dừng ở con số tổng — em soi theo từng nhóm và phát hiện nhóm câu hỏi ngoài phạm vi giảm 22 điểm %: bot trả lời chi tiết hơn thì cũng "nhiệt tình" trả lời cả câu đáng lẽ phải từ chối — đúng kiểu lỗi làm Air Canada thua kiện. Em thêm luật từ chối tường minh vào prompt, bổ sung 10 case bẫy vào dataset, chạy lại.
> **R**: Nhóm ngoài phạm vi phục hồi 96% pass, tổng điểm giữ nguyên mức cải thiện. Bài học em rút ra: con số tổng có thể che giấu thụt lùi cục bộ — luôn phải nhìn theo phân nhóm. Toàn bộ số liệu 3 lần chạy có trong repo GitHub của em.

Đây là chuẩn mực: bối cảnh gọn, hành động chi tiết có "em", kết quả có số, kèm bài học và bằng chứng.

## 6. Checklist tốt nghiệp

- [ ] Repo capstone: người lạ chạy được trong 15 phút, README có ảnh + số liệu
- [ ] 2 bản CV, mỗi bản khớp ngôn ngữ với loại JD tương ứng
- [ ] 20 câu STAR viết tay + đã nói thành tiếng ít nhất 2 lần mỗi câu
- [ ] 2 buổi mock interview với AI đã hoàn thành
- [ ] Đã nộp ít nhất 3 đơn thật

## 7. Sau khóa học — giữ đà trong lúc chờ offer

- Mỗi tuần thêm 1 cải tiến nhỏ vào capstone (thêm metric, thêm nhóm test case, thử model mới) — commit đều giữ GitHub "xanh".
- Viết 1-2 bài LinkedIn ngắn về điều đã học (ví dụ: "3 bias của LLM-as-judge và cách tôi chống") — nhà tuyển dụng có tìm thấy bạn.
- Mỗi buổi phỏng vấn = 1 vòng eval: ghi câu khó → cập nhật STAR → lần sau tốt hơn.
