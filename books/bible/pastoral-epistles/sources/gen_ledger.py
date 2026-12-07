#!/usr/bin/env python3
"""Write the per-commentator citation tables into 99-appendix-references.md between <!-- ledger:start --> / <!-- ledger:end -->.
Reads every chapter's ## 歷代注疏 section, collects each `> "..."` quote with its attribution line.
Each H2 contains the commentator's Chinese name (scripts/check-citation-ledger.py isolates by it); chapters are separate 第N章 tokens.
usage: python3 sources/gen_ledger.py [--check]"""
import glob, os, re, sys
BOOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REF = os.path.join(BOOK, '99-appendix-references.md')
START, END = '<!-- ledger:start -->', '<!-- ledger:end -->'
PEOPLE = [
    ('屈梭多模', '一、屈梭多模 (John Chrysostom)',
     '*Homilies on First Timothy*、*Second Timothy*、*Titus*，NPNF¹ 第13冊（Philip Schaff 編，公有領域），CCEL 全文 `ccel.org/ccel/s/schaff/npnf113/cache/npnf113.txt`，本地切出 `sources/commentary/chrysostom-{1tim,2tim,titus}.txt`，併為 `chrysostom-all.txt`。講次編號依各講標題；一講常涵蓋標題以外的經節，引文標的經節以該段內容為準。',
     'scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/chrysostom-all.txt --heading 屈梭多模'),
    ('加爾文', '二、加爾文 (John Calvin)',
     '*Commentaries on the Epistles to Timothy, Titus, and Philemon*（William Pringle 英譯，公有領域），CCEL `ccel.org/ccel/c/calvin/calcom43/cache/calcom43.txt`，本地切出 `sources/commentary/calvin-{1tim,2tim,titus}.txt`，併為 `calvin-all.txt`。',
     'scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/calvin-all.txt --heading 加爾文'),
    ('摩根', '三、摩根 (G. Campbell Morgan)',
     '〈The Message of I. Timothy〉〈The Message of II. Timothy〉〈The Message of Titus〉，*Living Messages of the Books of the Bible*, New Testament, Book Two (New York: Fleming H. Revell, 1912)，公有領域，OCR 全文（取自 `books/bible/thessanlonian2/sources/commentary/morgan-living-messages-nt.txt`），本地切出 `sources/commentary/morgan-living-{1tim,2tim,titus}.txt`；頁碼依 OCR 頁眉判讀（頁眉出現在引文之前者，引文在該頁）。每篇是貫通全卷的信息，不是逐節註釋，凡某章未收摩根，是因為該文沒有討論那一段。OCR 斷字（如 procla- mation）由 `scripts/verify-citations.py` 的 OCR 正規化處理，這類引文在核對報告中記為 OK-OCR。',
     'scripts/verify-citations.py books/bible/pastoral-epistles --source books/bible/pastoral-epistles/sources/commentary/morgan-all.txt --heading 摩根'),
    ('麥克阿瑟', '四、麥克阿瑟 (John MacArthur)',
     '提摩太前書（54-1 至 54-50）、提摩太後書（55-1 至 55-27）、提多書（56-1 至 56-26）系列講道逐字稿，取自 `gty.org/sermons/NN-N/…`（講道編號與講題見 `sources/commentary/gty-meta.tsv`），本地保存於 `sources/commentary/gty/`；講題與經文依各頁所印。',
     'scripts/verify-sermon-quotes.py books/bible/pastoral-epistles'),
]
def commentary(t):
    m = re.search(r'^## 歷代注疏.*?\n(.*?)(?=^## )', t, re.S | re.M); return m.group(1) if m else ''
def sections(b):
    p = re.split(r'^### (.*)$', b, flags=re.M); return list(zip(p[1::2], p[2::2]))
def quotes(body):
    out, lines = [], body.splitlines()
    for i, l in enumerate(lines):
        if l.startswith('> "'):
            attr = next((x for x in lines[i + 1:i + 3] if x.startswith('> —')), '')
            out.append((l[3:60].rstrip().rstrip('"'), attr[4:].strip()))
    return out
def build():
    rows = {k: [] for k, *_ in PEOPLE}
    for f in sorted(glob.glob(os.path.join(BOOK, '[01][0-9]-*.md'))):
        n = os.path.basename(f)
        if not re.match(r'(0[1-9]|1[0-3])-', n): continue
        ch = int(n[:2])
        for head, body in sections(commentary(open(f, encoding='utf-8').read())):
            for key, *_ in PEOPLE:
                if key in head:
                    for q, attr in quotes(body):
                        loc = re.findall(r'(Homily [IVX]+|on (?:1|2) Tim\. [\d:\-–]+|on Titus [\d:\-–]+|p+\. [\d\-–]+|sermon 5[4-6]-\d+)', attr)
                        rows[key].append((ch, ', '.join(loc) if loc else attr, q))
    out = []
    for key, title, desc, cmd in PEOPLE:
        r = rows[key]
        if not r: continue
        chs = sorted({c for c, _, _ in r})
        out += [f'## {title}', '', desc, '',
                f'逐字引文出現的章：{"、".join(f"第{c}章" for c in chs)}。共 {len(r)} 條，全部以 `{cmd}` 機器核校。', '',
                '| 章 | 出處 | 引文開頭 |',
                '|--------|------------------------------------|----------------------------------------------------------|']
        for c, loc, q in r: out.append(f'| {c} | {loc} | {q.replace("|", "/")}… |')
        out.append('')
    return '\n'.join(out)
def main():
    text = open(REF, encoding='utf-8').read(); a, b = text.find(START), text.find(END)
    new = text[:a + len(START)] + '\n' + build() + '\n' + text[b:]
    if '--check' in sys.argv:
        print('current' if new == text else 'STALE'); return 0 if new == text else 1
    open(REF, 'w', encoding='utf-8').write(new); print('ledger written')
if __name__ == '__main__': sys.exit(main())
