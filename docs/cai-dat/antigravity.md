# Cài vào Google Antigravity (App, CLI, IDE)

**Nên cài đủ 6 skill.** Các skill soạn giáo án và đề kiểm tra tự gọi `kiem-tra-dau-ra` để rà soát sau khi soạn; thiếu skill này thì bước rà soát bị bỏ qua.

## Cài cho mọi dự án
Thư mục `~/.gemini/config/skills/` dùng chung cho App, CLI và IDE. Tải [gdpt2018-skills-tat-ca.zip](https://github.com/SuperGrads/gdpt2018-skills/raw/main/dist/gdpt2018-skills-tat-ca.zip) rồi giải nén vào đó.

Windows (PowerShell):
```powershell
New-Item -ItemType Directory -Force "$env:USERPROFILE\.gemini\config\skills" | Out-Null
Expand-Archive -Force gdpt2018-skills-tat-ca.zip "$env:USERPROFILE\.gemini\config\skills"
```
macOS/Linux:
```bash
mkdir -p ~/.gemini/config/skills
unzip -o gdpt2018-skills-tat-ca.zip -d ~/.gemini/config/skills
```

## Chỉ cho một dự án
Giải nén vào `<thư mục dự án>/.agents/skills/`.

## Cách gọi
- Agent tự dùng skill khi thấy phù hợp, hoặc nêu tên skill trong lời nhắn.
- App, CLI: gõ `/khung-ke-hoach-bai-day`…; CLI vừa cài giữa phiên thì chạy `/skills reload`.
- IDE: xem skill đang bật trong menu **Customizations** ở khung agent.

## Cập nhật
Tải lại bộ đầy đủ và giải nén đè.

Tham khảo: [Agent skills – Antigravity](https://antigravity.google/docs/skills).
