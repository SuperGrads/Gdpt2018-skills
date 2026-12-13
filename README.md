# Skill AI cho giáo dục Việt Nam (GDPT 2018)

Thư viện skill AI mở, giúp AI (Claude, ChatGPT, Grok, Gemini, hoặc bất kỳ công cụ nào hỗ trợ định dạng Agent Skills) hỗ trợ giáo viên Việt Nam soạn giảng **đúng khung pháp quy hiện hành của Bộ GDĐT**, thay vì áp dụng các mẫu giáo án chung chung không phù hợp với chương trình Việt Nam.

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

### Cách 1 — Dán trực tiếp vào AI chat
Mở file SKILL.md của skill muốn dùng, copy toàn bộ nội dung, dán vào:
- **Claude**: lưu làm skill cá nhân, hoặc dán vào phần hướng dẫn của Project.
- **ChatGPT**: dán vào "Custom Instructions" hoặc phần hướng dẫn của một Custom GPT.
- **Grok / Gemini / công cụ khác**: dán vào system prompt / custom instructions tương ứng.
- **Perplexity**: vào **Spaces** (còn gọi "Projects") → tạo một Space mới → dán nội dung SKILL.md vào ô "Custom Instructions" của Space đó. Mọi câu hỏi hỏi trong Space này sẽ tự áp dụng theo skill.
- **Muse** (trợ lý AI của Meta): hiện Muse chủ yếu cho tùy chỉnh tên/tính cách/giọng điệu qua trò chuyện, chưa thấy ô riêng để nạp một văn bản hướng dẫn dài như SKILL.md. Cách tạm thời: dán nguyên nội dung skill vào đầu cuộc trò chuyện và nói "hãy làm theo hướng dẫn này cho các yêu cầu sau" — có thể chỉ áp dụng trong phiên chat đó, chưa chắc lưu lại lâu dài như Perplexity Spaces hay Claude Project.

Sau đó gõ yêu cầu bằng lời tự nhiên, ví dụ: *"Soạn giúp tôi kế hoạch bài dạy môn Ngữ văn lớp 7, bài ..., dạy 2 tiết."*

### Cách 2 — Dùng trang tạo câu lệnh (không cần đọc/dán SKILL.md)
Mở file [`tools/tao-lenh.html`](tools/tao-lenh.html) bằng trình duyệt bất kỳ (không cần cài đặt, không cần internet), điền các ô: môn học, lớp, tên bài dạy, số tiết... Bấm "Tạo câu lệnh", sao chép kết quả và dán vào AI chat đang dùng (Claude, ChatGPT, Grok...).

Trang này chỉ tạo ra **một câu lệnh văn bản** để dán đi, không tự gọi AI — nên dùng được với bất kỳ nền tảng AI nào, không bị khóa vào một hãng cụ thể.

## Giấy phép

Nội dung giáo dục trong thư viện này được phát hành theo giấy phép **CC BY-SA 4.0** (Creative Commons Attribution-ShareAlike 4.0): tự do sử dụng, chỉnh sửa, chia sẻ lại, miễn ghi nguồn và giữ cùng giấy phép. Toàn văn giấy phép: https://creativecommons.org/licenses/by-sa/4.0/deed.vi

## Miễn trừ trách nhiệm

Đây là công cụ hỗ trợ soạn thảo, không thay thế việc giáo viên tự thẩm định nội dung chuyên môn và đối chiếu văn bản pháp quy mới nhất. Tác giả không chịu trách nhiệm về việc sử dụng sai mục đích hoặc không cập nhật theo quy định hiện hành.
