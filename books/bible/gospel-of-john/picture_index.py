"""Use the same ordered study links for the print and reflowable picture indexes."""
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parent
ART = ROOT / 'illustrations'


def studies():
    scenes = json.loads((ART / 'scenes.json').read_text())['scenes']
    source_order = json.loads((ROOT / 'publication-manifest.json').read_text())['required_source_files']
    chapters = [name for name in source_order if re.match(r'(?:0[1-9]|1[0-9]|2[01])b?-', name)]
    if [s['chapter'] for s in scenes] != chapters or len(chapters) != 23:
        raise ValueError('Picture index and manuscript study order differ')
    for scene in scenes:
        name = scene['id']
        title = scene['title']
        if not re.fullmatch(r'[0-9]{2}b?-[a-z-]+', name) or not re.fullmatch('[一-鿿]+', title):
            raise ValueError(f'Invalid index entry {name} / {title}')
        chapter = (ROOT / scene['chapter']).read_text()
        anchor = '{#study-' + name + '}'
        ref = re.search(r'^\[約翰福音 (\d+:\d+-\d+)\]' + re.escape(anchor), chapter, re.M)
        if not ref or chapter.count(anchor) != 1 or chapter.count('](#john-scenes)') != 1:
            raise ValueError(f'Missing or repeated study link for {name}')
        if chapter.count('/illustrations/' + name + '.pdf)') != 1:
            raise ValueError(f'Wrong illustration in {scene["chapter"]}')
        yield name, title, ref[1]


def print_index():
    # Reuse the blank verso following the notices. Strip the 0.95 cm
    # typeset caption at thumbnail size and set a fresh title and folio.
    items = [r"""\clearpage
\thispagestyle{empty}
\phantomsection\label{john-scenes}
\pdfbookmark[0]{看圖讀經 · 插圖索引}{john-gallery}
\begingroup
\setlength{\parindent}{0pt}\setlength{\parskip}{0pt}
{\color{ChapterBlue}\Large\bfseries 看圖讀經}\hfill
{\small\color{TextGray}約翰福音\quad 二十三篇研讀}\par
{\color{ScriptureGold}\rule{\linewidth}{.7pt}}\par
{\small 選一幅圖，讀一段經文。圖下列出研讀範圍與正文頁碼。}\par\vspace{9pt}
"""]
    for i, (name, title, scope) in enumerate(studies()):
        if i and i % 4 == 0:
            items.append(r'\par\vspace{8pt}')
        elif i:
            items.append(r'\hfill%')
        items.append(r"""\hyperref[study-%s]{\begin{minipage}[t]{.235\linewidth}
\centering\linespread{1.04}\selectfont
\includegraphics[trim=0 0.98cm 0 0,clip,width=\linewidth]{books/bible/gospel-of-john/illustrations/%s.pdf}\\[2pt]
{\small\bfseries %s}\\[-1pt]
{\footnotesize\color{TextGray}%s\quad 頁\pageref*{study-%s}}
\end{minipage}}%%""" % (name, name, title, scope, name))
    items.append(r'\hfill\mbox{}\par\endgroup\clearpage')
    return '\n'.join(items)


def digital_index(output):
    lines = ['# 看圖讀經 · 插圖索引 {#john-scenes}', '',
             '選一幅圖，讀一段經文。第一章和第四章各分兩篇。', '', '::: {.scene-grid}', '']
    for name, title, scope in studies():
        # Render from the vector source, preserving the same crop as print.
        thumb = 'thumb-' + name
        subprocess.run(['pdftoppm', '-png', '-singlefile', '-scale-to', '480',
                        '-H', '184', str(ART / (name + '.pdf')), str(output / thumb)], check=True)
        # One link name per tile. Full descriptions belong to the destination.
        lines.extend([f'[![]({thumb}.png) {title}　{scope}](#study-{name})', ''])
    return '\n'.join(lines + [':::', ''])
