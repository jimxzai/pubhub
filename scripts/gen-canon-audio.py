#!/usr/bin/env python3
"""Build read-aloud scripts (and optional audio) for 信仰基石十三課 from the lesson files.

New believers often listen more than they read. For each lesson this writes a short script:
title -> 本課一句話 -> 背誦經文 -> 三個領受要點 -> 你看見耶穌了嗎 -> 禱告回應 -> 下一課,
into books/bible/canon/audio/NN-<slug>.txt, then (macOS only, `--say`) renders output/audio/NN-<slug>.m4a with the
Taiwan Mandarin voice `Meijia`. Scripts are generated, never hand-edited: change the lesson, rerun.

  python3 scripts/gen-canon-audio.py           # scripts only
  python3 scripts/gen-canon-audio.py --say     # scripts + audio (needs `say` and `afconvert`)
"""
import glob, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
B = os.path.join(ROOT, "books/bible/canon")
OUT_TXT = os.path.join(B, "audio")
OUT_AUD = os.path.join(ROOT, "output/audio")


def spoken(s):
    s = re.sub(r"\*\*|\*|`", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)

    def ref(m):
        c, v1, v2 = m.group(1), m.group(2), m.group(3)
        return f"{c}章{v1}節" + (f"到{v2}節" if v2 else "")
    s = re.sub(r"(\d+):(\d+)(?:-(\d+))?", ref, s)
    s = s.replace("──", "，").replace("─", "，").replace("——", "，").replace("…", "，")
    s = re.sub(r"[（(][^）)]*[）)]", "", s)  # drop parentheticals (refs, labels)
    s = s.replace("「", "").replace("」", "")
    return re.sub(r"\s+", " ", s).strip()


def section(t, head):
    m = re.search(rf"^## {re.escape(head)}.*?\n(.*?)(?=^## |\n::: \{{\.teacher\}}|\Z)", t, flags=re.S | re.M)
    return m.group(1) if m else ""


def main():
    os.makedirs(OUT_TXT, exist_ok=True)
    say = "--say" in sys.argv
    if say:
        os.makedirs(OUT_AUD, exist_ok=True)
    n = 0
    for f in sorted(glob.glob(os.path.join(B, "[0-1][0-9]-*.md"))):
        base = os.path.basename(f)
        if base[:2] > "13" or base.startswith("00"):
            continue
        t = open(f, encoding="utf-8").read().split("::: {.teacher}")[0]
        title = re.search(r"^# (.+?)(?: \(.*\))?$", t, flags=re.M).group(1)
        one = re.search(r"\*\*本課一句話\*\*：(.+?)(?: \\)?$", t, flags=re.M).group(1)
        verse = re.search(r"\*\*背誦經文\*\*：(.+)$", t, flags=re.M).group(1)
        points = re.findall(r"^\d\. (.+)$", section(t, "領受要點 (Truths Received)"), flags=re.M)
        jesus = re.search(r"\*\*你看見耶穌了嗎？\*\*(.+?)(?:\n\n|\n---)", t, flags=re.S).group(1)
        prayer = section(t, "生命應用 (Application)")
        prayer = re.search(r"### 禱告回應\n\n(.+?)\n", prayer).group(1)
        nxt = re.search(r"\*\*下一課\*\*：(.+)$", t, flags=re.M)
        parts = [f"第{int(base[:2])}課，{spoken(title)}。", f"本課一句話：{spoken(one)}", f"背誦經文：{spoken(verse)}"]
        for i, p in enumerate(points, 1):
            parts.append(f"第{['一','二','三','四'][i-1]}個要點：{spoken(p)}")
        parts += ["你看見耶穌了嗎？" + spoken(jesus), "我們一起禱告。" + spoken(prayer)]
        if nxt:
            parts.append("下一課：" + spoken(nxt.group(1)))
        text = "\n\n".join(parts) + "\n"
        txt = os.path.join(OUT_TXT, base.replace(".md", ".txt"))
        open(txt, "w", encoding="utf-8").write(text)
        n += 1
        if say:
            aiff = os.path.join(OUT_AUD, base.replace(".md", ".aiff"))
            m4a = aiff.replace(".aiff", ".m4a")
            subprocess.run(["say", "-v", "Meijia", "-r", "165", "-o", aiff, "-f", txt], check=True)
            subprocess.run(["afconvert", "-f", "m4af", "-d", "aac", aiff, m4a], check=True)
            os.remove(aiff)
    print(f"{n} script(s) written to {OUT_TXT}" + (f"; audio in {OUT_AUD}" if say else ""))


if __name__ == "__main__":
    main()
