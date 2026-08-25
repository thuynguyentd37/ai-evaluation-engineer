# Chương trình 12 tuần: Manual Tester → AI Data Analyst / AI Evaluation Specialist

> **Thời lượng**: 12 tuần × 5 ngày × 2h/ngày (~120 giờ)
> **Đối tượng**: Manual tester muốn chuyển sang AI Data Analyst / AI Evaluation / AI Automation
> **Phương pháp**: Learning by doing — mỗi ngày tối đa 30 phút lý thuyết, còn lại là thực hành có sản phẩm cụ thể, commit lên Git

---

## 1. Mục tiêu cuối khóa

Sau 12 tuần, bạn sẽ:

1. **Viết được Python và SQL** ở mức làm việc thực tế: xử lý dữ liệu, viết script kiểm tra, truy vấn và validate database.
2. **Test được hệ thống AI/LLM**: thiết kế test case cho chatbot, phát hiện hallucination, chấm điểm output bằng rubric, đo accuracy/precision/recall, xây eval pipeline chạy tự động.
3. **Xây được automation workflow bằng n8n**: kết nối API, LLM, database, xử lý lỗi, viết tài liệu playbook.
4. **Có 1 capstone project hoàn chỉnh trên GitHub** để đưa vào CV: hệ thống đánh giá & giám sát chất lượng chatbot.
5. **Sẵn sàng phỏng vấn**: trả lời được các câu hỏi chuyên môn của từng tuần + kể chuyện kinh nghiệm theo mô hình STAR.

## 2. Bảng ánh xạ kỹ năng ↔ yêu cầu tuyển dụng

Chương trình được thiết kế ngược từ 4 tin tuyển dụng thật (tháng 8/2026):

| Kỹ năng trong khóa | Money Forward — AI QA & Data Quality | Anduin — AI Enablement | Anduin — AI Automation | fram^ — AI Automation Engineer |
|---|---|---|---|---|
| Python (Tuần 1-2) | "Strong with Python for data automation" | "Proficiency in Python or JavaScript" | — | "Experience with JavaScript/TypeScript, Python" |
| SQL & data validation (Tuần 3) | "Strong knowledge of SQL and data validation techniques" | "Strong command of SQL... Supabase or PostgreSQL" | Quản lý data trong CRM | "Understanding of databases and SQL; PostgreSQL or Supabase is a plus" |
| API / JSON / webhook (Tuần 4) | "Experience testing APIs, web services" | "Deep comfort working with REST APIs, webhooks, and JSON" | "handling API connections, data mapping, error handling" | "Good understanding of APIs, webhooks, JSON" |
| LLM & prompt engineering (Tuần 5) | "Knowledge of prompt engineering or AI evaluation methods" | LLM routing | AI-powered integrations | "Experience integrating AI/LLM APIs" |
| AI evaluation (Tuần 6-7) | "Validate AI model outputs... hallucinations, bias... accuracy, precision, recall" | — | — | Đánh giá chất lượng agent |
| Data pipeline testing (Tuần 8) | "Validate data pipelines (ETL/ELT)... data anomalies, schema changes" | "optimizing data flows" | — | — |
| n8n automation (Tuần 9-10) | Test automation, CI/CD | "extend the capabilities of low-code tools like n8n or Flowise" | "Build, configure, and maintain automated workflows using n8n" | "Design, build, and maintain n8n workflows" |
| Git/GitHub (xuyên suốt) | CI/CD, DevOps | "Fluency in Git" | Tài liệu hóa | "GitHub, branches, pull requests, and code reviews" |
| Capstone (Tuần 11-12) | Tổng hợp toàn bộ | Tổng hợp toàn bộ | Automation playbook | Agent + workflow + database |

## 3. Lộ trình 12 tuần

| Tuần | Chủ đề | Sản phẩm cuối tuần |
|---|---|---|
| [01](curriculum/week_01.md) | Python cơ bản cho tester + Git | Script chấm điểm output chatbot rule-based, đã push lên GitHub |
| [02](curriculum/week_02.md) | Python xử lý dữ liệu (JSON, CSV, pandas) | Báo cáo phân tích 500 log hội thoại chatbot |
| [03](curriculum/week_03.md) | SQL & data validation | Bộ query kiểm tra data integrity trên PostgreSQL/Supabase |
| [04](curriculum/week_04.md) | API, JSON, webhook & API testing | Bộ test tự động cho public API bằng Python |
| [05](curriculum/week_05.md) | LLM & prompt engineering | Prompt trích xuất thông tin + báo cáo đo tỷ lệ đúng |
| [06](curriculum/week_06.md) | AI evaluation cơ bản (metrics, rubric, hallucination) | Golden dataset + rubric chấm điểm + báo cáo eval đầu tiên |
| [07](curriculum/week_07.md) | AI evaluation nâng cao (LLM-as-judge, RAG eval) | Eval harness 100 test case chạy tự động |
| [08](curriculum/week_08.md) | Data pipeline & data quality testing | Pipeline ETL nhỏ + bộ data quality check tự động |
| [09](curriculum/week_09.md) | n8n automation cơ bản | 3 workflow n8n + 1 automation playbook |
| [10](curriculum/week_10.md) | n8n + AI agents + database + Docker | Workflow AI agent đọc/ghi Supabase, chạy bằng Docker |
| [11](curriculum/week_11.md) | Capstone project — xây dựng | Hệ thống đánh giá & giám sát chất lượng chatbot (bản chạy được) |
| [12](curriculum/week_12.md) | Capstone hoàn thiện + CV + phỏng vấn STAR | Repo portfolio hoàn chỉnh + CV + bộ 20 câu trả lời STAR |

### Sơ đồ lộ trình

```mermaid
flowchart LR
    subgraph nenTang [Nền tảng - Tuần 1-4]
        python[Python] --> data[Xử lý dữ liệu]
        data --> sql[SQL]
        sql --> api[API testing]
    end
    subgraph aiEval [AI Evaluation - Tuần 5-8]
        llm[LLM + Prompt] --> evalCoBan[Eval cơ bản]
        evalCoBan --> evalNangCao[Eval nâng cao]
        evalNangCao --> pipeline[Data pipeline testing]
    end
    subgraph autoJob [Automation + Việc làm - Tuần 9-12]
        n8nCoBan[n8n cơ bản] --> n8nAgent[n8n + AI agent]
        n8nAgent --> capstone[Capstone]
        capstone --> cv[CV + Phỏng vấn]
    end
    nenTang --> aiEval --> autoJob
```

## 4. Khung nội dung mỗi tuần

Mỗi file `curriculum/week_XX.md` đều có cấu trúc thống nhất:

1. **Mục tiêu học tập** — đo được: "sau tuần này bạn làm được X"
2. **Lý thuyết cốt lõi** — ngắn gọn, ví dụ đời thường
3. **Case study thực tế** — tình huống từ doanh nghiệp thật
4. **Kế hoạch 5 ngày × 2h** — mỗi ngày có bài tập hands-on, code lưu trong `week_XX/` của repo
5. **Câu hỏi phỏng vấn thường gặp** — kèm gợi ý trả lời
6. **Checklist tự đánh giá** — tự kiểm tra trước khi sang tuần mới
7. **Đưa vào CV thế nào** — câu bullet mẫu mô tả kỹ năng vừa học

## 5. Cách dùng repo này

- Nội dung lý thuyết + bài tập: thư mục [curriculum/](curriculum/)
- Code thực hành của bạn: thư mục `week_01/`, `week_02/`... (mỗi ngày một thư mục con, ví dụ `week_01/day_01_git_setup/`)
- **Quy tắc vàng**: cuối mỗi ngày học, commit code lên Git với message rõ ràng. Đây vừa là thói quen chuyên nghiệp, vừa là bằng chứng học tập cho nhà tuyển dụng xem.

## 6. Công cụ cần cài (miễn phí)

| Công cụ | Dùng cho | Tuần bắt đầu cần |
|---|---|---|
| Python 3.9+ (đã có) | Toàn khóa | Tuần 1 |
| Git + tài khoản GitHub | Toàn khóa | Tuần 1 |
| VS Code hoặc Cursor | Toàn khóa | Tuần 1 |
| Tài khoản Supabase (free tier) | SQL, database | Tuần 3 |
| Postman | API testing | Tuần 4 |
| API key LLM (OpenAI/Gemini/Groq — Groq và Gemini có free tier) | LLM, evaluation | Tuần 5 |
| n8n (chạy local qua npx hoặc Docker) | Automation | Tuần 9 |
| Docker Desktop | Chạy n8n, đóng gói | Tuần 10 |
