# Cài vào Perplexity

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Perplexity Computer (cài làm skill)
Perplexity cần `SKILL.md` nằm ngay ở gốc file zip, nên dùng gói riêng:

| Skill | Dùng để | Tải |
|---|---|---|
| `khung-ke-hoach-bai-day` | soạn cả kế hoạch bài dạy | [khung-ke-hoach-bai-day.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/khung-ke-hoach-bai-day.zip) |
| `muc-tieu-bai-hoc` | viết, rà soát mục tiêu bài học | [muc-tieu-bai-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/muc-tieu-bai-hoc.zip) |
| `hoat-dong-hoc` | thiết kế các hoạt động học | [hoat-dong-hoc.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/hoat-dong-hoc.zip) |
| `hinh-thuc-va-xep-loai` | hình thức đánh giá, tính điểm, xếp loại | [hinh-thuc-va-xep-loai.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/hinh-thuc-va-xep-loai.zip) |
| `ma-tran-dac-ta-de-kiem-tra` | ma trận, bản đặc tả, đề kiểm tra | [ma-tran-dac-ta-de-kiem-tra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/ma-tran-dac-ta-de-kiem-tra.zip) |
| `kiem-tra-dau-ra` | tự rà soát giáo án, đề kiểm tra | [kiem-tra-dau-ra.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/perplexity/kiem-tra-dau-ra.zip) |

**Cần có:** gói dịch vụ có Perplexity Computer; tài khoản tổ chức cần quản trị viên cho phép tải skill. Giới hạn: mỗi file zip tối đa 20 MB và 100 file.

1. Tải 6 file zip ở bảng trên.
2. Trong Perplexity Computer, mở **Plugins** → **Add custom** → **Upload plugin or skill** (giao diện cũ: **Customize → Skills → Create skill → Upload skill**).
3. Tải lên từng file.

## Perplexity Spaces (không cần Computer)
1. Vào **Spaces**, tạo một Space mới (ví dụ "Soạn giảng GDPT 2018").
2. Dán nội dung [gdpt2018-skills-tat-ca.md](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.md) vào ô **Custom Instructions** của Space. Nếu bị giới hạn độ dài, chỉ dán skill cần dùng từ [`dist/mot-file/`](https://github.com/SuperGrads/gdpt2018-skills/tree/main/dist/mot-file).
3. Mọi câu hỏi trong Space đó sẽ áp dụng theo skill.

## Perplexity Agent API
Tải các gói trong `dist/perplexity/` lên làm custom skill trong API Project, rồi tham chiếu bằng ID trong mảng `skills` của request.

Tham khảo: [How to use Computer Skills](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills), [What is a skill](https://www.perplexity.ai/help-center/en/articles/2026102602-what-is-a-skill), [Agent API – Skills](https://docs.perplexity.ai/docs/agent-api/skills).
