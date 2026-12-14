# Cài vào ChatGPT

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Cần có
Tài khoản ChatGPT có tính năng Skills. Với workspace doanh nghiệp, quản trị viên phải bật Skills cho vai trò của bạn.

## Gói dùng
| Skill | Dùng để | Tải |
|---|---|---|
| `khung-ke-hoach-bai-day` | soạn cả kế hoạch bài dạy | [khung-ke-hoach-bai-day.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/khung-ke-hoach-bai-day.zip) |
| `muc-tieu-bai-hoc` | viết, rà soát mục tiêu bài học | [muc-tieu-bai-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/muc-tieu-bai-hoc.zip) |
| `hoat-dong-hoc` | thiết kế các hoạt động học | [hoat-dong-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/hoat-dong-hoc.zip) |
| `hinh-thuc-va-xep-loai` | hình thức đánh giá, tính điểm, xếp loại | [hinh-thuc-va-xep-loai.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/hinh-thuc-va-xep-loai.zip) |
| `ma-tran-dac-ta-de-kiem-tra` | ma trận, bản đặc tả, đề kiểm tra | [ma-tran-dac-ta-de-kiem-tra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/ma-tran-dac-ta-de-kiem-tra.zip) |
| `kiem-tra-dau-ra` | tự rà soát giáo án, đề kiểm tra | [kiem-tra-dau-ra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/kiem-tra-dau-ra.zip) |

## Các bước
1. Tải 6 file zip ở bảng trên.
2. Trong ChatGPT, ở thanh bên chọn **Plugins**, rồi chọn thẻ **Skills**.
3. Chọn **Add** (hoặc **Create**) → **Upload from your computer**, tải lên từng file zip.
4. Đợi ChatGPT quét xong; phần lớn skill dùng được ngay sau khi quét.

## Nếu tài khoản chưa có Skills
Tạo một **GPT tùy chỉnh** hoặc **Project**, dán nội dung [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) vào phần hướng dẫn (nếu bị giới hạn độ dài, chỉ dán skill cần dùng từ thư mục [`dist/mot-file/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/mot-file)).

## Cập nhật
Xóa skill cũ trong thẻ Skills, tải bản mới lên.

## Lỗi thường gặp
- *Skill hiện là đã cài nhưng ChatGPT báo không thấy trong phiên:* thử cuộc trò chuyện mới, hoặc xóa và tải lại skill.

Tham khảo: [Skills in ChatGPT – OpenAI Help Center](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).
