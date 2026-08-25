# AI Evaluation Engineer

Lộ trình 12 tuần (2h/ngày) chuyển từ Manual Tester sang **AI Data Analyst / AI Evaluation / AI Automation Specialist**, thiết kế ngược từ yêu cầu của các tin tuyển dụng thật.

## Bắt đầu từ đâu

1. Đọc [CURRICULUM.md](CURRICULUM.md) — mục tiêu khóa học, bảng ánh xạ kỹ năng với các job description, lộ trình tổng.
2. Học theo từng tuần trong [curriculum/](curriculum/) — mỗi tuần 1 file, chia sẵn 5 ngày × 2h, có lý thuyết, case study, bài tập, câu hỏi phỏng vấn.
3. Code thực hành lưu vào thư mục `week_XX/` tương ứng, commit lên Git mỗi ngày.

## Lộ trình

| Giai đoạn | Tuần | Nội dung |
|---|---|---|
| Nền tảng | [01](curriculum/week_01.md)–[04](curriculum/week_04.md) | Python + Git, xử lý dữ liệu (JSON/CSV/pandas), SQL + data validation, API testing |
| AI Evaluation | [05](curriculum/week_05.md)–[08](curriculum/week_08.md) | LLM + prompt engineering, eval cơ bản (metrics/rubric/hallucination), eval nâng cao (LLM-as-judge/RAG), data pipeline testing |
| Automation + Việc làm | [09](curriculum/week_09.md)–[12](curriculum/week_12.md) | n8n cơ bản, n8n + AI agents + Docker, capstone project, CV + phỏng vấn STAR |

## Setup

Dùng Python 3.9+ (`python3` trên macOS). Từ thư mục gốc:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

Các công cụ khác (Supabase, Postman, API key LLM, n8n, Docker) sẽ được hướng dẫn cài đúng tuần cần dùng — xem bảng công cụ trong [CURRICULUM.md](CURRICULUM.md).

## Cấu trúc repo

```
CURRICULUM.md          # Tổng quan khóa học
curriculum/            # Nội dung 12 tuần (week_01.md ... week_12.md)
week_01/ ... week_10/  # Code thực hành theo tuần
capstone/              # Capstone project (tuần 11-12)
```

## Tiến độ hiện tại

- `week_01/day_05_python_basics/` — Python cơ bản: biến, chuỗi, điều kiện, rule-based evaluator (đã có, dùng lại trong tuần 1).

```bash
python3 week_01/day_05_python_basics/evaluator.py
```
