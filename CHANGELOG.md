# Lịch sử thay đổi

## 1.1.0 (2026-12-14)

- Thêm hướng dẫn cài riêng cho từng nền tảng trong `docs/cai-dat/`: Claude, Claude Code, ChatGPT, Gemini, Grok, Google Antigravity, Perplexity (Computer, Spaces, Agent API), Meta Muse và công cụ khác.
- Thêm thư mục `dist/` với gói đóng sẵn: zip từng skill cho Claude/ChatGPT/Gemini/Grok, zip SKILL.md ở gốc cho Perplexity, file .md từng skill, bộ đầy đủ dạng zip và dạng một file.
- Thêm `scripts/build.py` để tạo lại `dist/`.
- Chuẩn hóa phần đầu (frontmatter) các SKILL.md theo chuẩn Agent Skills: thêm `license`, chuyển `domain`, `cap-ap-dung`, `can-cu-phap-ly`, `do-tin-cay` vào `metadata`, để các nền tảng không từ chối trường lạ. Nội dung hướng dẫn của skill giữ nguyên.
- README: cập nhật cách dùng (cài làm skill là cách chính; dán vào phần hướng dẫn là cách dự phòng).

## 1.0.0

- Domain 1 (soạn kế hoạch bài dạy): khung-ke-hoach-bai-day, muc-tieu-bai-hoc, hoat-dong-hoc.
- Domain 2 (kiểm tra, đánh giá): hinh-thuc-va-xep-loai, ma-tran-dac-ta-de-kiem-tra.
- Domain 3 (rà soát chất lượng): kiem-tra-dau-ra.
- Trang tạo câu lệnh `tools/tao-lenh.html`.
