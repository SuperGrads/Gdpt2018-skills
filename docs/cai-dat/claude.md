# Cài vào Claude (claude.ai, ứng dụng máy tính, điện thoại)

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Gói dùng
Mỗi skill một file zip (bên trong là thư mục skill, không cần giải nén):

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
2. Mở **Customize → Skills** (claude.ai/customize/skills).
3. Tải lên **từng file zip một**, rồi bật từng skill.

## Cách dùng
Gõ yêu cầu bằng lời tự nhiên, ví dụ *"Soạn kế hoạch bài dạy Ngữ văn lớp 7, bài …, 2 tiết"*. Claude tự chọn skill hợp với yêu cầu. Muốn gọi thẳng: gõ `/khung-ke-hoach-bai-day` (hoặc tên skill khác).

## Cập nhật
Xóa skill cũ trong **Customize → Skills**, tải file zip mới lên. Skill không tự cập nhật từ GitHub.

## Lỗi thường gặp
- *Không nhận file:* file zip phải có thư mục skill ở ngoài cùng (ví dụ `kiem-tra-dau-ra/SKILL.md`). Đừng giải nén rồi nén lại các file bên trong.

Tham khảo: [Create custom skills – Claude](https://claude.com/docs/skills/how-to).
