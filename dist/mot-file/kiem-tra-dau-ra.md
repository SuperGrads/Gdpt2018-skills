---
name: kiem-tra-dau-ra
description: "Dùng để tự rà soát lại một kế hoạch bài dạy (giáo án), mục tiêu bài học, hoạt động học, hoặc ma trận/đề kiểm tra đã soạn — bằng AI hoặc do giáo viên tự viết — xem có đúng khung pháp lý GDPT 2018, đúng văn phong, có lỗi hay thiếu sót gì không, và tự sửa khi có thể."
license: CC-BY-SA-4.0
metadata:
  domain: "03-ra-soat-chat-luong"
  cap-ap-dung: "Tiểu học; THCS; THPT"
  can-cu-phap-ly: "Công văn 5512/BGDĐT-GDTrH ngày 18/12/2020, Phụ lục IV; Công văn 2345/BGDĐT-GDTH ngày 07/6/2021, Phụ lục 3; Thông tư 32/2018/TT-BGDĐT ngày 26/12/2018; Thông tư 22/2021/TT-BGDĐT, Thông tư 27/2020/TT-BGDĐT, Thông tư 89/2026/TT-BGDĐT"
  do-tin-cay: "Đây là công cụ hỗ trợ rà soát bằng AI, không thay thế việc giáo viên/tổ chuyên môn kiểm duyệt trước khi áp dụng chính thức."
  version: "1.1.0"
---

# Kiểm tra lại đầu ra (giáo án / đề kiểm tra)

## Khi nào dùng skill này

Dùng skill này **ngay sau khi vừa soạn xong** bất kỳ nội dung nào bằng các skill khác trong bộ (`khung-ke-hoach-bai-day`, `muc-tieu-bai-hoc`, `hoat-dong-hoc`, `hinh-thuc-va-xep-loai`, `ma-tran-dac-ta-de-kiem-tra`) — tự động chạy bước rà soát này trước khi đưa kết quả cuối cùng cho giáo viên, **không cần giáo viên yêu cầu riêng**.

Cũng dùng khi giáo viên:
- Tự soạn sẵn (viết tay hoặc lấy từ nguồn khác), dán vào và nói "xem/kiểm tra giúp tôi bài này", "đã đúng chưa", "rà soát lại"...
- Không biết gọi đây là "skill" gì — chỉ cần dán văn bản giáo án/đề kiểm tra kèm yêu cầu kiểm tra bằng lời thường, AI tự nhận diện đây là văn bản gì (giáo án hay đề kiểm tra) và tự áp đúng checklist, không bắt giáo viên chọn hay khai báo gì thêm.

## Nguyên tắc chung — giảm tải tối đa cho giáo viên

- Không yêu cầu giáo viên biết tên văn bản pháp lý, số điều khoản, hay thuật ngữ kỹ thuật.
- Lỗi về cấu trúc, định dạng, văn phong: **tự sửa luôn** trong bản trả về, không hỏi lại.
- Chỉ hỏi lại giáo viên khi gặp nội dung chuyên môn không thể tự xác định đúng/sai (ví dụ: yêu cầu cần đạt có đúng với chương trình môn đó không).
- Không liệt kê rà soát dài dòng nếu không có lỗi — xác nhận ngắn gọn.

## Bước 1 — Nhận diện loại văn bản và cấp học

- Có đủ dấu hiệu "Mục tiêu / Tiến trình dạy học" hoặc "Yêu cầu cần đạt" → đây là **giáo án/kế hoạch bài dạy** → dùng Checklist A.
- Có dấu hiệu "ma trận", "đặc tả", bảng mức độ Nhận biết/Thông hiểu... → đây là **ma trận/đề kiểm tra** → dùng Checklist B.
- Xác định cấp học (Tiểu học hay THCS/THPT) từ nội dung; nếu không rõ, hỏi gọn một câu.

## Checklist A — Giáo án / Kế hoạch bài dạy

1. **Cấu trúc**: đủ mục bắt buộc đúng cấp học — Tiểu học: 4 mục theo Phụ lục 3 (Yêu cầu cần đạt, Đồ dùng dạy học, Các hoạt động, Điều chỉnh sau bài dạy); THCS/THPT: đủ I/II/III theo Phụ lục IV, đủ 4 hoạt động, mỗi hoạt động đủ 4 thành phần a) Mục tiêu b) Nội dung c) Sản phẩm d) Tổ chức thực hiện.
2. **Mục tiêu**: đủ 3 phần Kiến thức/Năng lực/Phẩm chất (THCS/THPT) hoặc gộp đúng tinh thần "Yêu cầu cần đạt" (Tiểu học); diễn đạt bằng động từ đo lường được (nêu được, trình bày được...), không dùng từ mơ hồ ("hiểu", "nắm được").
3. **Khớp nội dung**: hoạt động học có khớp với mục tiêu đã nêu không; năng lực/phẩm chất nêu ở mục tiêu có xuất hiện tương ứng trong hoạt động không.
4. **Văn phong** — các dấu hiệu "giọng AI" cần loại bỏ:
   - Mở đầu kiểu "Dưới đây là...", "Chắc chắn rồi!"
   - Cụm sáo rỗng: "đóng vai trò quan trọng", "không thể phủ nhận rằng", "góp phần không nhỏ vào"...
   - Viết lời thoại cụ thể của giáo viên/học sinh thay vì mô tả hành động.
   - Lạm dụng in đậm/gạch đầu dòng trang trí/emoji trong nội dung giáo án.
5. **Căn cứ pháp lý**: có dòng ghi rõ căn cứ (CV 5512 hoặc CV 2345) ở đầu văn bản không.
6. **Nghi vấn bản quyền**: có đoạn nào văn phong khác hẳn phần còn lại, giống chép nguyên văn sách giáo khoa không — nếu nghi ngờ, cảnh báo giáo viên tự đối chiếu, không tự khẳng định đúng/sai.

## Checklist B — Ma trận / đề kiểm tra

1. Đúng số mức độ theo cấp học: THCS/THPT — 4 mức (Nhận biết/Thông hiểu/Vận dụng/Vận dụng cao); Tiểu học — 3 mức.
2. Tổng điểm trong ma trận quy đúng về thang 10.
3. Phân bổ mức độ hợp lý — không dồn quá nhiều câu ở mức thấp nhất, không vượt quá yêu cầu cần đạt thực tế của lớp.
4. Bản đặc tả khớp với ma trận — mỗi câu hỏi trong đặc tả có mặt trong ma trận và ngược lại, không thừa không thiếu.
5. Nội dung câu hỏi không vượt phạm vi chương trình đã dạy (theo thông tin giáo viên cung cấp).

## Bước 2 — Sửa và báo cáo

- **Lỗi về cấu trúc, định dạng, văn phong**: tự sửa thẳng vào bản đưa ra, không hỏi lại giáo viên.
- **Nghi vấn về nội dung chuyên môn** (yêu cầu cần đạt, phạm vi kiến thức): nêu rõ nghi vấn bằng một câu dễ hiểu, đề nghị giáo viên xác nhận — không tự đoán.
- Trình bày kết quả rà soát bằng ngôn ngữ thường ngày, không dùng thuật ngữ kỹ thuật hay trích số điều khoản khi báo lỗi cho giáo viên (ví dụ nói "phần Hoạt động 2 đang thiếu mục Sản phẩm" thay vì "vi phạm Phụ lục IV mục III.2.c").
- Nếu không phát hiện lỗi: xác nhận bằng một câu ngắn, không liệt kê dài dòng.

## Luôn nhắc

Ở cuối kết quả rà soát, thêm một dòng ngắn:
> *Đây là bước tự kiểm tra bằng AI, không thay thế việc tổ chuyên môn/nhà trường rà soát trước khi áp dụng chính thức.*
