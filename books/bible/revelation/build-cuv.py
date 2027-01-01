"""Assemble the separate Chinese Scripture reading edition without editing the bilingual master."""
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import os
import argparse

BOOK = Path(__file__).resolve().parent
ROOT = BOOK.parents[2]
QUESTIONS = """約翰把這封信交給誰？讀到第三節，找出分享這份福氣的三個動作。
約翰仆倒以後，按在他身上的是哪一隻手？回頭看，那隻手原先拿著甚麼？
以弗所人當初做過哪些事？把第二節和第五節放在一起，主今天要他們拾回甚麼？
誰說士每拿貧窮？誰又稱他們富足？讀到第十節，看看主把甚麼交給忠心的人。
在這封信裡，哪一個名字是大家都知道的？哪一個名字只有領受的人知道？
主稱許教會哪些事比起初更多？祂要那些仍然忠心的人持守到甚麼時候？
把信的開頭和末尾連起來讀。人的名聲和生命冊上的名字，分別由誰判斷？
在敞開的門前，主說這間教會有多少力量？他們用這一點力量做了甚麼？
先讀十七節，再讀二十節。自以為一樣都不缺的人，若聽見敲門聲，會怎樣回答？
目光從寶座移向四周。長老先戴著冠冕，後來把冠冕放在哪裡？他們唱了甚麼？
遮住第六節，先聽長老說誰得勝了。再讀第六節，站在寶座前的是誰？
第五印揭開時，祭壇底下的人問了甚麼？第六印揭開時，地上的人又問了甚麼？
先找約翰聽見的數目，再找他看見的人群。白衣人手中拿著甚麼？口裡呼喊甚麼？
寂靜之後，從金壇升上去的是甚麼？接著從同一座壇取下、倒在地上的又是甚麼？
四次號聲依次觸及哪些地方？用手指順著經文，找出那個一再出現的分數。
哪些人沒有受到蝗蟲的傷害？讀到最後兩節，活下來的人仍不肯放下甚麼？
約翰正要寫的時候，天上的聲音制止了他。後來同一個聲音又吩咐他去做甚麼？
兩位見證人倒下時，人們怎樣慶祝？三天半以後，旁觀的人為甚麼害怕？
號聲一響，天上怎樣宣告地上的國？長老聽見這話，改變了甚麼姿勢？
龍在天上失去了甚麼位置？讀到十一節，弟兄們是怎樣勝過那控告者的？
誰給獸權柄？人們向獸提出的那個問題，透露他們把盼望寄託在甚麼上？
先看獸的角，再聽牠的聲音。外貌叫你想起誰？聲音又讓你認出誰？
把上一章的末尾和這一章的開頭並讀。兩群人的額上各有甚麼記號？
留意兩次收割。誰拿著鐮刀？收下來的葡萄最後被丟進哪裡？
唱歌的人站在哪裡？歌中提到哪兩個名字？他們把榮耀歸給誰？
倒碗的天使宣告神的審判公義。受災的人怎樣回應？找出兩次提到悔改的地方。
女人手裡的杯，外面是甚麼做的？裡面又裝了甚麼？約翰看見她時有甚麼反應？
在商人的貨單上，排在最後的是甚麼？再聽他們的哀哭，他們最捨不得的是甚麼？
是誰預備好了？誰賜下細麻衣？把第七、八節一起讀，想想這兩件事為何相連。
白馬上的騎士叫甚麼名字？請把這一段對祂的幾個稱呼逐一讀出來。
天使手裡拿著甚麼？龍被捆綁以後，有哪一件事暫時不能再做？
海、死亡和陰間交出了誰？再看寶座前展開的書卷，哪一本特別提到了名字？
聲音從哪裡傳來？誰要親自擦去人的眼淚？請慢慢讀完那幾樣要過去的事。
順著河往上游看，水從哪裡流出？再看兩岸，樹上的葉子為誰預備？
十七節裡，誰在說「來」？到了二十節，誰應許要來？請把最後的禱告讀出聲來。""".splitlines()


def between(text, start, end, replacement):
    left = text.index(start)
    right = text.index(end, left + len(start))
    return text[:left] + replacement + text[right:]


def prepare(work):
    dest = work / 'books/bible/revelation'
    dest.mkdir(parents=True)
    shutil.copy2(BOOK/'figure-markup.py', dest)
    (dest / 'figures').symlink_to(BOOK / 'figures', target_is_directory=True)
    studies = sorted([*BOOK.glob('0[1-9]*.md'), *BOOK.glob('1[0-4]*.md')])
    assert len(studies) == len(QUESTIONS) == 35
    for source in [*BOOK.glob('[01]*.md'), *BOOK.glob('99*.md'), BOOK / 'elder-wong-systematic-study.md']:
        if source.name == '99-appendix-references.md':
            continue  # Editorial ledger, not a reader-facing chapter.
        text = source.read_text()
        if source in studies:
            n = studies.index(source) + 1
            assert '{#study-%02d}' % n in text
            text = text.replace('2.52in','3.65in').replace('章中英對讀','章線上閱讀').replace('CUV,NASB1995&cols=2','CUV')
            text = between(text, '## 配詩 (Opening Hymn)', r'\clearpage',
                           '## 看圖讀經\n\n' + QUESTIONS[n-1] + '\n\n')
            text = between(text, '### English — NASB', '## 背景', '---\n\n')
            text = between(text, '## 歷代注疏', '### 麥克阿瑟深讀', '## 注釋選讀 (Commentary)\n\n')
            end_credit = text.index('\n', text.index('> 出處：', text.index('### 麥克阿瑟深讀')))
            text = text[:end_credit] + '\n\n---\n\n' + text[text.index('## 詩篇回應'):]
            text = between(text, '## 聖詩默想', '## 老弟兄查經法', '')
        if source.name.startswith('15'):
            start = {'a':'## 一位注疏家', 'b':'## 奧古斯丁', 'c':'## 誰坐在寶座上'}[source.name[2]]
            text = between(text, start, '## 讓話語住在裏面', '')
        if source.name.startswith('99d'):
            text = text.replace('與 *New American Standard Bible*（1995）並列','為經文底本').replace('可供對讀','可供線上閱讀')
            text = between(text, '**摩根**', '## 延伸閱讀',
                           '**麥克阿瑟**　「注釋選讀」由編者根據 John MacArthur 的 *Revelation 1–11* 與 *Revelation 12–22*（The MacArthur New Testament Commentary）及 Grace to You 講道系列撮述。關於被提和千禧年的次序，請並讀卷末專題〈主必再來〉。\n\n')
        text = text.replace('注疏的引文與撮述','注疏撮述的來源').replace('選唱一首本週的配詩','選讀一段本週的詩篇')
        assert not re.search('NASB|中譯：|Opening Hymn|Hymn Meditation|Hymns & Psalms|gty.org/sermons/', text), source
        (dest / source.name).write_text(text)
    for name in ['templates/pdf/revelation.latex','scripts/build-revelation-consolidated.sh']:
        text = (ROOT / name).read_text()
        text = text.replace('2026 整編版','2026 和合本圖像版')
        if name.endswith('sh'):
            text = between(text,'  Scripture quotations taken','  封面與封底','')
            text = text.replace('本版供教會內部研讀，非賣品。','和合本圖像版 · 供免費研讀，非賣品。')
            text = text.replace('revelation-consolidated.', 'revelation-cuv.')
        else:
            text = text.replace('我必快來 — 啟示錄研讀','我必快來 — 啟示錄研讀（和合本圖像版）').replace('NASB 1995','三十五幅插圖').replace(', NASB,',',')
            text = re.sub(r'^English: New American Standard Bible.*\n','',text,flags=re.M)
        (work / name).parent.mkdir(parents=True,exist_ok=True)
        (work / name).write_text(text)
    shutil.copytree(ROOT/'scripts/lib',work/'scripts/lib')
    return work / 'scripts/build-revelation-consolidated.sh'


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=ROOT/'output')
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix='revelation-cuv-') as temp:
        builder = prepare(Path(temp))
        subprocess.run(['bash',str(builder)],check=True,
                       env=dict(os.environ,REVELATION_OUTPUT_DIR=str(args.output.resolve())))
