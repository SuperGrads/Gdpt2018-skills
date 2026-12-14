# Skill AI cho giáo dục Việt Nam (GDPT 2018)

Thư viện skill AI mở, giúp AI (Claude, ChatGPT, Gemini, Grok, Perplexity, Google Antigravity, Meta Muse, hoặc bất kỳ công cụ nào hỗ trợ định dạng Agent Skills) hỗ trợ giáo viên Việt Nam soạn giảng **đúng khung pháp quy hiện hành của Bộ GDĐT**, thay vì áp dụng các mẫu giáo án chung chung không phù hợp với chương trình Việt Nam.

Lấy cảm hứng từ dự án [education-agent-skills](https://github.com/GarethManning/education-agent-skills) của Gareth Manning, nhưng xây lại hoàn toàn dựa trên văn bản pháp quy của Việt Nam.

## Domain 1 (giai đoạn 1): Soạn kế hoạch bài dạy (giáo án)

Áp dụng cho **mọi môn học, mọi lớp 1–12** (Tiểu học, THCS, THPT), gồm 3 skill:

| Skill | Dùng khi nào |
|---|---|
| [`khung-ke-hoach-bai-day`](domains/01-soan-ke-hoach-bai-day/khung-ke-hoach-bai-day/SKILL.md) | Soạn cả một kế hoạch bài dạy hoàn chỉnh — tự nhận diện cấp học, áp đúng khung |
| [`muc-tieu-bai-hoc`](domains/01-soan-ke-hoach-bai-day/muc-tieu-bai-hoc/SKILL.md) | Chỉ cần viết/rà soát phần Mục tiêu (Kiến thức/Năng lực/Phẩm chất) |
| [`hoat-dong-hoc`](domains/01-soan-ke-hoach-bai-day/hoat-dong-hoc/SKILL.md) | Chỉ cần thiết kế chi tiết các hoạt động học |

## Domain 2: Kiểm tra, đánh giá học sinh

Áp dụng cho **mọi môn học, mọi lớp 1–12**, gồm 2 skill:

| Skill | Dùng khi nào |
|---|---|
| [`hinh-thuc-va-xep-loai`](domains/02-kiem-tra-danh-gia/hinh-thuc-va-xep-loai/SKILL.md) | Hỏi về hình thức đánh giá, cách tính điểm, xếp loại học lực/rèn luyện, điều kiện lên lớp, khen thưởng |
| [`ma-tran-dac-ta-de-kiem-tra`](domains/02-kiem-tra-danh-gia/ma-tran-dac-ta-de-kiem-tra/SKILL.md) | Lập ma trận, bản đặc tả và soạn đề kiểm tra định kỳ |

## Domain 3: Rà soát chất lượng đầu ra

| Skill | Dùng khi nào |
|---|---|
| [`kiem-tra-dau-ra`](domains/03-ra-soat-chat-luong/kiem-tra-dau-ra/SKILL.md) | Tự rà soát lại một giáo án/đề kiểm tra đã soạn (bằng AI hoặc tự viết) — kiểm tra cấu trúc, văn phong, tự sửa lỗi khi có thể. Các skill ở Domain 1 và Domain 2 tự động gọi skill này sau khi soạn xong; cũng dùng được độc lập, chỉ cần dán văn bản và nói "kiểm tra giúp tôi". |

## Căn cứ pháp lý

- Thông tư 32/2018/TT-BGDĐT (26/12/2018) — Chương trình GDPT tổng thể
- Công văn 5512/BGDĐT-GDTrH (18/12/2020) — khung Kế hoạch bài dạy THCS, THPT (Phụ lục IV)
- Công văn 2345/BGDĐT-GDTH (07/6/2021) — khung Kế hoạch bài dạy Tiểu học (Phụ lục 3)
- Thông tư 22/2021/TT-BGDĐT, Thông tư 27/2020/TT-BGDĐT và Thông tư 89/2026/TT-BGDĐT (sửa đổi) — quy định đánh giá học sinh

**Lưu ý quan trọng:** văn bản pháp quy giáo dục có thể được sửa đổi theo thời gian (ví dụ Thông tư 89/2026/TT-BGDĐT vừa sửa đổi Thông tư 22/2021 và 27/2020, hiệu lực từ 1/12/2026). Nội dung skill phản ánh văn bản hiện hành tại thời điểm biên soạn — thầy/cô nên đối chiếu lại bản mới nhất từ Bộ GDĐT trước khi sử dụng cho mục đích chính thức (hồ sơ chuyên môn, thanh kiểm tra...).

## Cách dùng

### Cách 1 — Cài làm skill (khuyên dùng)
Claude, ChatGPT, Gemini, Grok, Perplexity, Google Antigravity… đều đã hỗ trợ tải skill lên. Mỗi nền tảng có hướng dẫn riêng trong [`docs/cai-dat/`](docs/cai-dat/):

| Nền tảng | Gói | Hướng dẫn |
|---|---|---|
| Claude (claude.ai, ứng dụng) | 6 file trong [`dist/claude/`](dist/claude/) | [Claude](docs/cai-dat/claude.md) |
| Claude Code | [gdpt2018-skills-tat-ca.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.zip) | [Claude Code](docs/cai-dat/claude-code.md) |
| ChatGPT | 6 file trong [`dist/claude/`](dist/claude/) | [ChatGPT](docs/cai-dat/chatgpt.md) |
| Gemini (Spark, Enterprise) | 6 file trong [`dist/claude/`](dist/claude/) | [Gemini](docs/cai-dat/gemini.md) |
| Grok | 6 file trong [`dist/claude/`](dist/claude/) | [Grok](docs/cai-dat/grok.md) |
| Google Antigravity | [gdpt2018-skills-tat-ca.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.zip) | [Antigravity](docs/cai-dat/antigravity.md) |
| Perplexity (Computer, Spaces, API) | 6 file trong [`dist/perplexity/`](dist/perplexity/) | [Perplexity](docs/cai-dat/perplexity.md) |
| Meta Muse | [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) | [Muse](docs/cai-dat/muse.md) |
| Công cụ khác | tùy cách công cụ nhận skill | [Công cụ khác](docs/cai-dat/cong-cu-khac.md) |

**Nên cài đủ 6 skill**: các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn.

Sau khi cài, gõ yêu cầu bằng lời tự nhiên, ví dụ: *"Soạn giúp tôi kế hoạch bài dạy môn Ngữ văn lớp 7, bài ..., dạy 2 tiết."*

### Cách 2 — Dán vào phần hướng dẫn của AI (khi nền tảng chưa có Skills)
Dán nội dung [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) (cả 6 skill) hoặc một file trong [`dist/mot-file/`](dist/mot-file/) (từng skill) vào:
- **Claude**: phần hướng dẫn của Project.
- **ChatGPT**: phần hướng dẫn của một GPT tùy chỉnh hoặc Project.
- **Gemini**: phần hướng dẫn của một Gem.
- **Perplexity**: ô Custom Instructions của một Space.
- **Muse**: đính kèm file vào cuộc trò chuyện (xem [hướng dẫn Muse](docs/cai-dat/muse.md)).

### Cách 3 — Dùng trang tạo câu lệnh (không cần cài gì)
Mở file [`tools/tao-lenh.html`](tools/tao-lenh.html) bằng trình duyệt bất kỳ (không cần cài đặt, không cần internet), điền các ô: môn học, lớp, tên bài dạy, số tiết... Bấm "Tạo câu lệnh", sao chép kết quả và dán vào AI chat đang dùng (Claude, ChatGPT, Grok...).

Trang này chỉ tạo ra **một câu lệnh văn bản** để dán đi, không tự gọi AI — nên dùng được với bất kỳ nền tảng AI nào, không bị khóa vào một hãng cụ thể.

## Cấu trúc kho

```
domains/                       mã nguồn 6 skill (mỗi skill một thư mục có SKILL.md)
dist/
├── claude/                    mỗi skill một file zip, thư mục skill bên trong
├── perplexity/                mỗi skill một file zip, SKILL.md ở gốc
├── mot-file/                  mỗi skill một file .md
├── gdpt2018-skills-tat-ca.zip cả 6 thư mục skill (Claude Code, Antigravity)
└── gdpt2018-skills-tat-ca.md  cả 6 skill gộp một file (Muse, ô hướng dẫn tùy chỉnh)
docs/cai-dat/                  hướng dẫn cài cho từng nền tảng
tools/tao-lenh.html            trang tạo câu lệnh
scripts/build.py               tạo lại thư mục dist/: python3 scripts/build.py
```

## Giấy phép

Nội dung giáo dục trong thư viện này được phát hành theo giấy phép **CC BY-SA 4.0** (Creative Commons Attribution-ShareAlike 4.0): tự do sử dụng, chỉnh sửa, chia sẻ lại, miễn ghi nguồn và giữ cùng giấy phép. Toàn văn giấy phép: https://creativecommons.org/licenses/by-sa/4.0/deed.vi

## Miễn trừ trách nhiệm

Đây là công cụ hỗ trợ soạn thảo, không thay thế việc giáo viên tự thẩm định nội dung chuyên môn và đối chiếu văn bản pháp quy mới nhất. Tác giả không chịu trách nhiệm về việc sử dụng sai mục đích hoặc không cập nhật theo quy định hiện hành.
