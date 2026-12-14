# Cài vào Gemini

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Gói dùng
| Skill | Dùng để | Tải |
|---|---|---|
| `khung-ke-hoach-bai-day` | soạn cả kế hoạch bài dạy | [khung-ke-hoach-bai-day.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/khung-ke-hoach-bai-day.zip) |
| `muc-tieu-bai-hoc` | viết, rà soát mục tiêu bài học | [muc-tieu-bai-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/muc-tieu-bai-hoc.zip) |
| `hoat-dong-hoc` | thiết kế các hoạt động học | [hoat-dong-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/hoat-dong-hoc.zip) |
| `hinh-thuc-va-xep-loai` | hình thức đánh giá, tính điểm, xếp loại | [hinh-thuc-va-xep-loai.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/hinh-thuc-va-xep-loai.zip) |
| `ma-tran-dac-ta-de-kiem-tra` | ma trận, bản đặc tả, đề kiểm tra | [ma-tran-dac-ta-de-kiem-tra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/ma-tran-dac-ta-de-kiem-tra.zip) |
| `kiem-tra-dau-ra` | tự rà soát giáo án, đề kiểm tra | [kiem-tra-dau-ra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/claude/kiem-tra-dau-ra.zip) |

## Ứng dụng Gemini (Gemini Spark)
**Cần có:** Skills hiện chỉ có trong **Gemini Spark**, trên ứng dụng Gemini điện thoại, ứng dụng Gemini trên Mac và gemini.google.com; người dùng từ 18 tuổi.

1. Tải 6 file zip.
2. Mở Gemini, chuyển sang **Spark**, vào trang **Skills**.
3. Chọn **Create** → **Upload**, chọn từng file `.zip` (hoặc từng file `SKILL.md`).

## Gemini Enterprise
1. Đăng nhập Gemini Enterprise trên web, mở **Skills**.
2. Chọn **Import**, kéo từng file zip vào, bấm **Import**.

Gemini Enterprise yêu cầu mỗi file zip chỉ có một `SKILL.md`, ở gốc hoặc trong một thư mục bọc ngoài; mô tả tối đa 1.024 ký tự (các skill ở đây dưới 300 ký tự). Nếu báo lỗi cấu trúc, dùng gói trong [`dist/perplexity/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/perplexity) (`SKILL.md` ở gốc).

## Nếu chưa có Skills
Tạo một **Gem**, dán nội dung [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) hoặc skill cần dùng vào phần hướng dẫn.

## Cập nhật
Xóa skill cũ, tải bản mới lên.

Tham khảo: [Create and manage skills for Gemini Apps](https://support.google.com/gemini?p=pn_skills), [Gemini Enterprise – Create and manage skills](https://docs.cloud.google.com/gemini/enterprise/docs/skills).
