#!/usr/bin/env python3
"""Đóng gói các skill trong domains/ thành gói cho từng nền tảng.

Kết quả trong dist/:
  claude/<skill>.zip             thư mục skill bên trong (Claude, ChatGPT, Gemini, Grok)
  perplexity/<skill>.zip         SKILL.md nằm ở gốc file zip (Perplexity Computer, Gemini Enterprise khi cần)
  mot-file/<skill>.md            riêng file SKILL.md (công cụ nhận một file .md)
  gdpt2018-skills-tat-ca.zip     cả 6 thư mục skill, giải nén vào thư mục skills (Claude Code, Antigravity…)
  gdpt2018-skills-tat-ca.md      cả 6 skill gộp một file (Meta Muse, ô hướng dẫn tùy chỉnh)

Chạy từ thư mục gốc repo:  python3 scripts/build.py
"""
import glob
import os
import re
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, "dist")


def skills():
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, "domains", "*", "*", "SKILL.md"))):
        d = os.path.dirname(p)
        out.append((os.path.basename(d), d))
    return out


def files_in(d):
    for base, _, fs in os.walk(d):
        for f in sorted(fs):
            p = os.path.join(base, f)
            yield p, os.path.relpath(p, d)


def zip_skill(path, d, prefix):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for p, rel in files_in(d):
            z.write(p, os.path.join(prefix, rel) if prefix else rel)


def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    for sub in ("claude", "perplexity", "mot-file"):
        os.makedirs(os.path.join(DIST, sub))
    all_zip = zipfile.ZipFile(os.path.join(DIST, "gdpt2018-skills-tat-ca.zip"), "w", zipfile.ZIP_DEFLATED)
    combined = [
        "# Bộ skill GDPT 2018 – bản gộp một file\n\n"
        "Gồm 6 skill: khung-ke-hoach-bai-day, muc-tieu-bai-hoc, hoat-dong-hoc, hinh-thuc-va-xep-loai, "
        "ma-tran-dac-ta-de-kiem-tra, kiem-tra-dau-ra. Khi một skill nhắc tới skill khác (ví dụ "
        "\"áp dụng skill `kiem-tra-dau-ra`\"), hãy dùng phần có tiêu đề **SKILL: kiem-tra-dau-ra** bên dưới. "
        "Chọn skill theo dòng `description` ở đầu mỗi phần.\n\n"
        "Nguồn: github.com/SuperGrads/gdpt2018-skills · Giấy phép CC BY-SA 4.0\n"
    ]
    for name, d in skills():
        zip_skill(os.path.join(DIST, "claude", f"{name}.zip"), d, name)
        zip_skill(os.path.join(DIST, "perplexity", f"{name}.zip"), d, "")
        shutil.copyfile(os.path.join(d, "SKILL.md"), os.path.join(DIST, "mot-file", f"{name}.md"))
        for p, rel in files_in(d):
            all_zip.write(p, os.path.join(name, rel))
        text = open(os.path.join(d, "SKILL.md"), encoding="utf-8").read()
        combined.append(f"\n\n---\n\n# SKILL: {name}\n\n{text.strip()}\n")
    all_zip.close()
    open(os.path.join(DIST, "gdpt2018-skills-tat-ca.md"), "w", encoding="utf-8").write("".join(combined))
    for base, _, fs in os.walk(DIST):
        for f in sorted(fs):
            p = os.path.join(base, f)
            print(f"{os.path.relpath(p, ROOT)}: {os.path.getsize(p) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
