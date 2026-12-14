# Công cụ khác

Các skill theo chuẩn mở Agent Skills (agentskills.io), nên nhiều công cụ khác cũng dùng được. Chọn gói theo cách công cụ nhận skill:

| Công cụ nhận | Dùng gói |
|---|---|
| File zip có **thư mục** skill bên trong | từng file trong [`dist/claude/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/claude) |
| File zip có `SKILL.md` ở **gốc** | từng file trong [`dist/perplexity/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/perplexity) |
| Chỉ **một file** `.md` | từng file trong [`dist/mot-file/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/mot-file), hoặc [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) |
| Chép **thư mục** vào ổ đĩa (công cụ lập trình, agent chạy trên máy) | giải nén [gdpt2018-skills-tat-ca.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.zip) vào thư mục skill của công cụ |
| Chỉ có ô **hướng dẫn tùy chỉnh** | dán [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md); bị giới hạn độ dài thì chỉ dán skill cần dùng |

Mẹo: không biết công cụ cần gói nào thì thử gói `dist/claude/` trước, báo lỗi cấu trúc thì thử `dist/perplexity/`, cuối cùng mới dùng file `.md`.

## Không cài gì cả: trang tạo câu lệnh
Mở [`tools/tao-lenh.html`](../../tools/tao-lenh.html) bằng trình duyệt, điền môn, lớp, bài, số tiết…, bấm **Tạo câu lệnh**, rồi dán kết quả vào bất kỳ AI chat nào.
