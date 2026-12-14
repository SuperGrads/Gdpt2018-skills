# Cài vào Claude Code

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Cách nhanh: tải bộ đầy đủ
Tải [gdpt2018-skills-tat-ca.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.zip) và giải nén vào thư mục skill cá nhân:

macOS/Linux:
```bash
mkdir -p ~/.claude/skills
unzip -o gdpt2018-skills-tat-ca.zip -d ~/.claude/skills
```
Windows (PowerShell):
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.claude\skills" | Out-Null
Expand-Archive -Force gdpt2018-skills-tat-ca.zip "$env:USERPROFILE\.claude\skills"
```

## Hoặc từ repo
```bash
git clone https://github.com/SuperGrads/gdpt2018-skills.git
mkdir -p ~/.claude/skills
cp -r gdpt2018-skills/domains/*/* ~/.claude/skills/
```

Kết quả đúng: có 6 thư mục như `~/.claude/skills/khung-ke-hoach-bai-day/SKILL.md`. Chỉ cho một dự án: chép vào `<dự án>/.claude/skills/`.

## Cách dùng
Yêu cầu bằng lời tự nhiên, hoặc gõ `/khung-ke-hoach-bai-day`, `/kiem-tra-dau-ra`…

## Cập nhật
Tải lại bộ đầy đủ và giải nén đè, hoặc `git pull` rồi chép lại.
