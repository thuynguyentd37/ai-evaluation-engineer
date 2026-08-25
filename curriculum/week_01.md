# Tuần 1 — Python cơ bản cho tester + Git

> Code thực hành lưu trong `week_01/`. Bạn đã có sẵn `week_01/day_05_python_basics/` — tuần này sẽ hệ thống hóa lại và bổ sung phần còn thiếu.

## 1. Mục tiêu học tập

Sau tuần này, bạn làm được:

- [ ] Viết chương trình Python có biến, điều kiện, vòng lặp, hàm — không cần nhìn mẫu
- [ ] Dùng list và dict để lưu và xử lý dữ liệu test
- [ ] Viết một script chấm điểm output chatbot theo luật (rule-based evaluator)
- [ ] Dùng Git: init, add, commit, push lên GitHub, viết commit message tử tế

## 2. Lý thuyết cốt lõi (giải thích kiểu tester)

- **Biến** = ô nhớ có tên, giống một cell trong Excel mà bạn đặt tên được.
- **List** = một cột dữ liệu trong Excel (danh sách test case). **Dict** = một dòng có tiêu đề cột (1 test case với các trường: input, expected, actual).
- **Điều kiện `if`** = bước "so sánh expected vs actual" bạn vẫn làm bằng mắt khi test manual — giờ viết thành code để máy làm thay.
- **Vòng lặp `for`** = "chạy lại bước kiểm tra này cho 500 test case" — thứ mà test manual không bao giờ làm nổi trong 2 giờ.
- **Hàm** = một test procedure được đặt tên, gọi lại được nhiều lần.
- **Git** = "lịch sử chỉnh sửa có thể quay lui" cho code, giống track changes trong Word nhưng mạnh hơn. GitHub = nơi lưu trữ online, đồng thời là portfolio của bạn.

## 3. Case study thực tế

**Tình huống**: Một công ty fintech (giống Money Forward) ra mắt chatbot tư vấn khách hàng. Team QA có 3 ngày để kiểm tra 1.000 câu trả lời của chatbot trước khi release. Test bằng mắt: mỗi câu mất ~1 phút → 16 giờ liên tục, không khả thi và dễ sót lỗi.

**Giải pháp thực tế**: QA viết một script Python ~50 dòng, kiểm tra tự động các luật cơ bản: câu trả lời có rỗng không, có chứa từ cấm không (ví dụ "cam kết lợi nhuận" — vi phạm quy định tài chính), có dài quá 500 ký tự không, có chứa từ khóa bắt buộc không. Script lọc ra 87 câu vi phạm trong 3 giây. QA chỉ cần review kỹ 87 câu đó thay vì 1.000 câu.

**Bài học**: Đây chính là tư duy cốt lõi của AI evaluation — *dùng code để lọc thô hàng loạt, dành mắt người cho những ca khó*. Cuối tuần này bạn sẽ tự viết script tương tự.

## 4. Kế hoạch 5 ngày

### Ngày 1 — Cài đặt + Git cơ bản (2h)

- **Lý thuyết (30')**: Git là gì, tại sao nhà tuyển dụng nào cũng đòi. Vòng đời: `working dir → staging → commit → push`.
- **Thực hành (90')**:
  1. Tạo tài khoản GitHub (nếu chưa có), cài Git, cấu hình `user.name` / `user.email`.
  2. Push repo này lên GitHub của bạn.
  3. Tập chu trình: sửa file → `git status` → `git add` → `git commit -m "..."` → `git push`. Lặp lại 5 lần cho quen tay.
  4. Viết file `week_01/day_01_git_setup/notes.md` ghi lại các lệnh Git bằng lời của bạn.
- **Sản phẩm**: repo trên GitHub có ít nhất 5 commit.

### Ngày 2 — Biến, kiểu dữ liệu, chuỗi (2h)

- **Lý thuyết (20')**: int, float, str, bool. Các thao tác chuỗi hay dùng khi kiểm tra output AI: `.lower()`, `.strip()`, `.startswith()`, `in`, `len()`, f-string.
- **Thực hành (100')**: làm lại + mở rộng `week_01/day_05_python_basics/variables.py` và `strings.py`. Bài tập: cho 5 câu trả lời chatbot (hard-code), viết code in ra độ dài, kiểm tra có chứa từ "xin lỗi" không, chuyển hết về chữ thường để so sánh.
- **Sản phẩm**: `week_01/day_02_strings/check_responses.py`.

### Ngày 3 — Điều kiện + vòng lặp (2h)

- **Lý thuyết (20')**: `if/elif/else`, so sánh (`==`, `!=`, `>`, `in`), `for` qua list, `while` khi cần lặp đến khi đạt điều kiện.
- **Thực hành (100')**: viết chương trình phân loại 10 câu trả lời chatbot thành PASS/FAIL theo 3 luật: không rỗng, ≤ 500 ký tự, không chứa từ cấm. In báo cáo: tổng số, số pass, số fail, tỷ lệ %.
- **Sản phẩm**: `week_01/day_03_conditions/classify.py`.

### Ngày 4 — List, dict, hàm (2h)

- **Lý thuyết (25')**: list các thao tác (`append`, index, slice), dict (`keys`, `values`, truy cập bằng key), hàm (`def`, tham số, `return`). Cấu trúc "list các dict" — dạng dữ liệu bạn sẽ gặp cả đời làm AI evaluation (mỗi dict = 1 test case).
- **Thực hành (95')**: chuyển bài ngày 3 sang dùng list-of-dicts: `[{"id": 1, "question": "...", "answer": "..."}, ...]`. Tách mỗi luật kiểm tra thành 1 hàm riêng (`check_not_empty(answer)`, `check_length(answer)`, `check_banned_words(answer)`).
- **Sản phẩm**: `week_01/day_04_functions/checks.py`.

### Ngày 5 — Mini project: Rule-based evaluator (2h)

- **Thực hành toàn bộ (120')**: gộp mọi thứ đã học, viết `evaluator.py` hoàn chỉnh (tham khảo `week_01/day_05_python_basics/evaluator.py` có sẵn):
  1. Dữ liệu: 20 test case dạng list-of-dicts (tự nghĩ câu hỏi/trả lời cho một chatbot ngân hàng giả định).
  2. 4 luật kiểm tra, mỗi luật một hàm, mỗi luật có mức phạt điểm riêng.
  3. Hàm `evaluate(test_case)` trả về dict: `{"id": ..., "score": ..., "failed_rules": [...]}`.
  4. In báo cáo tổng: điểm trung bình, top 3 luật bị vi phạm nhiều nhất.
  5. Commit + push với message mô tả rõ.
- **Sản phẩm**: `week_01/day_05_python_basics/` hoàn thiện — đây là phiên bản 0.1 của capstone project sau này.

## 5. Câu hỏi phỏng vấn thường gặp

1. **"Bạn là manual tester, tại sao chúng tôi tin bạn code được?"**
   → Đừng nói "em đang học". Hãy nói: *"Em đã viết script Python chấm điểm tự động output chatbot theo rule — repo GitHub đây ạ. Từ góc nhìn tester, em biết chính xác cần kiểm tra gì; code chỉ là công cụ để kiểm tra nhanh hơn 100 lần."*
2. **"Sự khác nhau giữa list và dict? Khi nào dùng cái nào?"**
   → List khi thứ tự quan trọng và các phần tử cùng loại (danh sách test case). Dict khi cần tra cứu theo tên trường (1 test case với input/expected/actual).
3. **"Git branch là gì, tại sao phải commit thường xuyên?"**
   → Branch = bản sao để thử nghiệm không phá bản chính. Commit thường xuyên = có điểm quay lui, teammate review được từng bước nhỏ.

## 6. Checklist tự đánh giá cuối tuần

- [ ] Tự viết được hàm nhận 1 chuỗi, trả về True/False theo điều kiện — không nhìn mẫu
- [ ] Giải thích được list-of-dicts là gì và tại sao nó phổ biến trong test data
- [ ] Repo GitHub có ≥ 10 commit với message rõ nghĩa
- [ ] Chạy được `evaluator.py` với 20 test case và đọc hiểu từng dòng code trong đó

## 7. Đưa vào CV thế nào

> *"Xây dựng script Python chấm điểm tự động output của chatbot theo bộ luật cấu hình được (độ dài, từ cấm, từ khóa bắt buộc), giảm thời gian review thủ công từ hàng giờ xuống vài giây."*
