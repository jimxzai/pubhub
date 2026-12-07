#!/usr/bin/env python3
"""Generate templates/pdf/pastoral-epistles.latex from templates/pdf/2-thessalonians.latex.

Head (fonts, ucharclasses, cover machinery, chapter styles) is inherited unchanged except the palette and PDF
metadata; the tail (covers, title page, diagrams, colophon, back cover) is this book's own. Re-run to regenerate.
"""
import os, re
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..', '..'))
SRC = os.path.join(ROOT, 'templates/pdf/2-thessalonians.latex')
DST = os.path.join(ROOT, 'templates/pdf/pastoral-epistles.latex')
lines = open(SRC, encoding='utf-8').read().split('\n')
cut = next(i for i, l in enumerate(lines) if l.startswith('%% FRONT MATTER')) - 1   # the '%% ----' line above it
head = '\n'.join(lines[:cut])

R = [
    ('% PubHub Second Thessalonians Template (derived from james.latex, 2026-10)',
     '% PubHub Pastoral Epistles Template (derived from 2-thessalonians.latex / james.latex, 2026-11)\n'
     '% Regenerate with books/bible/pastoral-epistles/sources/make_template.py'),
    ('% Primary colors - Dusk plum for 2 Thessalonians (the Day, the order of time)',
     '% Primary colors - forest green and aged brass for the Pastoral Epistles (the Shepherd\'s staff)'),
    ('\\definecolor{ChapterGreen}{RGB}{72,44,78}         % Dusk plum for chapters (name kept from james.latex)',
     '\\definecolor{ChapterGreen}{RGB}{34,76,52}         % Forest green for chapters (name kept from james.latex)'),
    ('\\definecolor{ScriptureGold}{RGB}{165,125,55}      % Gold for scripture refs',
     '\\definecolor{ScriptureGold}{RGB}{160,120,45}      % Aged brass for scripture refs'),
    ('\\definecolor{ApplicationBg}{RGB}{250,247,251}     % Light plum for application',
     '\\definecolor{ApplicationBg}{RGB}{247,250,247}     % Light sage for application'),
    ('this book\'s dusk-plum/gold palette instead of Revelation\'s navy.', 'this book\'s forest-green/brass palette instead of Revelation\'s navy.'),
    ('% Cover gradient (near-black plum at top to the book\'s own', '% Cover gradient (near-black green at top to the book\'s own'),
    ('\\definecolor{GreenDark}{RGB}{18,10,22}', '\\definecolor{GreenDark}{RGB}{9,26,17}'),
    ('\\definecolor{GreenLight}{RGB}{72,44,78}', '\\definecolor{GreenLight}{RGB}{34,76,52}'),
    ('pdftitle={帖撒羅尼迦後書研讀 — Second Thessalonians Deep Study}', 'pdftitle={盡職：三提研讀 — Fulfilling My Ministry: The Pastoral Epistles}'),
    ('pdfsubject={帖撒羅尼迦後書逐段研讀：神的次序——那日必到，那日未到，從起初到榮光，按次序而活}',
     'pdfsubject={提摩太前書、提摩太後書、提多書逐章研讀：盡職事奉——神先救、先託付，恩典教導人行善，祂再顯現}'),
    ('pdfkeywords={帖撒羅尼迦後書, 2 Thessalonians, 聖經研讀, Bible study, 和合本, NASB, 主的日子, 末世論, 查經}',
     'pdfkeywords={提摩太前書, 提摩太後書, 提多書, 教牧書信, 三提, 盡職, 1 Timothy, 2 Timothy, Titus, Pastoral Epistles, 聖經研讀, Bible study, 和合本, NASB, 查經}'),
]
for a, b in R:
    assert a in head, a[:50]
    head = head.replace(a, b)
assert 'Thessalon' not in head, [l for l in head.split('\n') if 'Thessalon' in l]

TAIL = r'''
%% --------------------------------------------
%% FRONT MATTER
%% --------------------------------------------
\frontmatter
\pagestyle{empty}

% Front cover — full-bleed, light-on-dark — the true first page of the book
\CoverBackground
\CoverBorder
\begin{titlepage}
\thispagestyle{empty}
\color{CoverCream}
\begin{center}
\vspace*{0.9cm}

\coveremblem[CoverGoldBright]

\vspace{0.4cm}

\publishersmark[CoverGoldBright]

\vspace{0.5cm}

\fleuron[CoverGoldBright]\hspace{0.3cm}{\color{CoverGoldBright}\rule{1.6in}{0.4pt}}\hspace{0.3cm}\fleuron[CoverGoldBright]

\vspace{0.5cm}

% Main title
{\fontsize{40}{46}\selectfont\bfseries\color{CoverCream} 盡職}\\[0.25cm]
{\didotfont\large\itshape\color{CoverGoldBright} Fulfilling My Ministry}

\vspace{0.7cm}

% Book title
{\fontsize{22}{28}\selectfont\bfseries\color{CoverCream} 三提研讀}\\[0.2cm]
{\baskervillefont\itshape\normalsize\color{CoverGoldBright} The Pastoral Epistles: 1 Timothy · 2 Timothy · Titus}

\vspace{0.8cm}

% Key verse — thin gold rule frame, reading light on dark
\begin{minipage}{4.3in}
\centering
{\color{CoverGoldBright}\rule{4.3in}{0.6pt}}
\vspace{0.35cm}
\small\itshape\color{CoverCream}
你卻要凡事謹慎，忍受苦難，做傳道的工夫，盡你的職分。\\[0.2em]
{\baskervillefont\footnotesize\color{CoverCream} "But you, be sober in all things, endure hardship, do the work of an evangelist, fulfill your ministry." --- 2 Timothy 4:5}
\vspace{0.35cm}
{\color{CoverGoldBright}\rule{4.3in}{0.6pt}}
\end{minipage}

\vspace{0.75cm}

% Core theme
{\normalsize\color{CoverGoldBright}\bfseries 你把所受的託付，守住了嗎？}\\[0.12cm]
{\baskervillefont\itshape\footnotesize\color{CoverCream} Are you guarding what was entrusted to you?}

\vfill

$if(author)$
{\normalsize\color{CoverCream} $author$}\\[0.3cm]
$endif$

$if(publisher)$
{\small\color{CoverCream} $publisher$}\\[0.15cm]
$endif$

$if(date)$
{\small\color{CoverCream} $date$}
$else$
{\small\color{CoverCream} \today}
$endif$

\vspace{0.4cm}
\fleuron[CoverGoldBright]\hspace{0.35cm}{\color{CoverGoldBright}\rule{1.8in}{0.4pt}}\hspace{0.35cm}\fleuron[CoverGoldBright]

\end{center}
\end{titlepage}
\cleardoublepage

% Title page
\begin{titlepage}
\thispagestyle{empty}
\begin{center}
\vspace*{0.8cm}

\crosssymbol\hspace{0.3cm}{\color{ScriptureGold}\rule{2.5in}{1pt}}\hspace{0.3cm}\crosssymbol

\vspace{0.5cm}

{\fontsize{36}{42}\selectfont\bfseries\color{ChapterGreen} 盡職}\\[0.2cm]
{\large\itshape\color{LightGray} Fulfilling My Ministry}

\vspace{0.7cm}

{\fontsize{22}{28}\selectfont\bfseries 三提研讀}\\[0.15cm]
{\normalsize The Pastoral Epistles: 1 Timothy, 2 Timothy, Titus}

\vspace{0.6cm}

% Key verse in box
\fcolorbox{ScriptureGold}{ScriptureBg}{%
\begin{minipage}{4in}
\centering
\vspace{0.3cm}
\small\itshape\color{CommentaryBrown}
那美好的仗我已經打過了，當跑的路我已經跑盡了，\\
所信的道我已經守住了。\\[0.2em]
\footnotesize I have fought the good fight, I have finished the course,\\
I have kept the faith. --- 2 Timothy 4:7
\vspace{0.3cm}
\end{minipage}
}

\vspace{0.8cm}

% Book structure: three letters, thirteen chapters (width is not scaled by [scale]; 2.9*0.7 clears 1.9cm boxes)
\begin{tikzpicture}[scale=0.7]
  \node[font=\footnotesize\bfseries,color=ChapterGreen] at (0,3.5) {Book Structure 書卷結構};

  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=2.6cm,minimum height=0.6cm,font=\tiny] at (-4.6,2) {1 Timothy 1–6};
  \node[font=\tiny,color=LightGray] at (-4.6,1.5) {神的家 · 問題};

  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=2.6cm,minimum height=0.6cm,font=\tiny] at (0,2) {2 Timothy 1–4};
  \node[font=\tiny,color=LightGray] at (0,1.5) {神的託付 · 盡忠};

  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=2.6cm,minimum height=0.6cm,font=\tiny] at (4.6,2) {Titus 1–3};
  \node[font=\tiny,color=LightGray] at (4.6,1.5) {神的恩典 · 執行};

  \draw[->,color=ScriptureGold,thick] (-3.2,2) -- (-1.5,2);
  \draw[->,color=ScriptureGold,thick] (1.5,2) -- (3.2,2);

  \node[draw=ScriptureGold,fill=ScriptureBg,rounded corners,minimum width=5.6cm,minimum height=0.6cm,font=\small\bfseries] at (0,0.3) {Between Two Appearings};
  \node[font=\tiny,color=LightGray] at (0,-0.2) {兩次顯現之間盡職};
\end{tikzpicture}

\vfill

{\normalsize\color{ScriptureGold}\bfseries 作者：保羅（寫給提摩太與提多）}\\[0.1cm]
{\footnotesize\color{LightGray} Author: Paul, to Timothy and Titus}

\vspace{0.5cm}

$if(author)$
{\normalsize $author$}\\[0.3cm]
$endif$

$if(publisher)$
{\small $publisher$}\\[0.15cm]
$endif$

$if(date)$
{\small $date$}
$else$
{\small \today}
$endif$

\vspace{0.3cm}
\crosssymbol\hspace{0.3cm}{\color{ScriptureGold}\rule{2.5in}{1pt}}\hspace{0.3cm}\crosssymbol

\end{center}
\end{titlepage}

% Diagram page — appearings (counts from SBLGNT, see the Greek vocabulary appendix) and grace before works
\thispagestyle{empty}
\begin{center}
\vspace*{0.5cm}
{\Large\bfseries\color{ChapterGreen} 兩次顯現之間}\\[0.1cm]
{\normalsize Between Two Appearings}

\vspace{0.8cm}

\begin{tikzpicture}[scale=0.9]
  \node[font=\large\bfseries,color=ChapterGreen] at (-3.3,4.6) {已經顯現 Appeared};
  \node[font=\large\bfseries,color=ChapterGreen] at (3.3,4.6) {將要顯現 Will Appear};

  % NOTE: `text=` (not `color=`) after `fill=` -- `color` is a meta-key that would repaint the fill.
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (-3.3,3.5) {救主基督耶穌的顯現\\提後 1:10};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (-3.3,2.3) {神救眾人的恩典已經顯明\\多 2:11};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (-3.3,1.1) {神的恩慈和慈愛顯明\\多 3:4};

  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (3.3,3.5) {直到我們的主耶穌基督顯現\\提前 6:14};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (3.3,2.3) {憑著他的顯現和他的國度\\提後 4:1};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (3.3,1.1) {凡愛慕他顯現的人\\提後 4:8};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=5.2cm,minimum height=0.9cm,font=\small,text=TextGray,align=center] at (3.3,-0.1) {至大的神和救主的榮耀顯現\\多 2:13};

  \node[draw=ScriptureGold,fill=ScriptureBg,rounded corners,font=\small\bfseries,text=CommentaryBrown,align=center] at (0,-1.9) {盡職在兩次顯現之間：守住所託付的，直到祂顯現\\Guard what was entrusted, until His appearing};

  \draw[->,ScriptureGold,line width=1.5pt] (-1.2,0.6) -- (-0.5,-1.2);
  \draw[->,ScriptureGold,line width=1.5pt] (1.2,-0.7) -- (0.5,-1.2);
\end{tikzpicture}

\vspace{1cm}

{\Large\bfseries\color{ChapterGreen} 恩典在行為之先}\\[0.1cm]
{\normalsize Grace Before Works}

\vspace{0.5cm}

\begin{tikzpicture}[scale=0.8]
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=4.6cm,font=\tiny,align=center] at (-3.4,1) {2 次：行為不是得救的根據\\提後 1:9「不是按我們的行為」\\多 3:5「並不是因我們自己所行的義」};
  \node[draw=ChapterGreen,fill=ApplicationBg,rounded corners,minimum width=4.6cm,font=\tiny,align=center] at (3.4,1) {14 次：好行為是得救的果子\\提前 6 · 提後 2 · 多 6\\多 3:8「留心做正經事業」};
  \draw[->,ScriptureGold,thick] (-0.9,1) -- (0.9,1);
\end{tikzpicture}

\vspace{0.5cm}
{\footnotesize\color{LightGray} 「他便救了我們；並不是因我們自己所行的義，乃是照他的憐憫。」— 多 3:5}
\end{center}
\cleardoublepage

% Diagram page — the Elder's four points (as recorded in the study files) and the three letters as one
\thispagestyle{empty}
\begin{center}
\vspace*{0.5cm}
{\Large\bfseries\color{ChapterGreen} 盡職四大點}\\[0.1cm]
{\normalsize Four Points of Fulfilling Ministry}\\[0.1cm]
{\footnotesize\color{LightGray} 據倉庫整理檔所錄（2024/8/29；2025/8/15）；每一節裏，都已有神的供應}

\vspace{0.7cm}

\begin{tikzpicture}[scale=0.9]
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.3cm,minimum height=1.5cm,font=\small,text=TextGray,align=center] at (-5.4,2) {\textbf{① 恩賜挑旺起來}\\提後 1:6\\{\footnotesize 神所給的恩賜}};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.3cm,minimum height=1.5cm,font=\small,text=TextGray,align=center] at (-1.8,2) {\textbf{② 善道牢牢守住}\\提後 1:14\\{\footnotesize 靠聖靈}};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.3cm,minimum height=1.5cm,font=\small,text=TextGray,align=center] at (1.8,2) {\textbf{③ 在恩典上剛強}\\提後 2:1\\{\footnotesize 在基督耶穌的恩典裏}};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.3cm,minimum height=1.5cm,font=\small,text=TextGray,align=center] at (5.4,2) {\textbf{④ 無愧的工人}\\提後 2:15\\{\footnotesize 在神面前得蒙喜悅}};
  \draw[->,ScriptureGold,thick] (-3.7,2) -- (-3.5,2);
  \draw[->,ScriptureGold,thick] (-0.1,2) -- (0.1,2);
  \draw[->,ScriptureGold,thick] (3.5,2) -- (3.7,2);
\end{tikzpicture}

\vspace{1cm}

{\Large\bfseries\color{ChapterGreen} 三提合一}\\[0.1cm]
{\normalsize The Three Letters as One}\\[0.1cm]
{\footnotesize\color{LightGray} 「串成一體：問題，盡忠，執行 3提」（整理檔所記 2024/5/23）}

\vspace{0.7cm}

\begin{tikzpicture}[scale=0.9]
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.6cm,minimum height=1.4cm,font=\small,text=TextGray,align=center] at (-4.2,1) {\textbf{提摩太前書}\\問題\\{\footnotesize 神的家（6 章）}};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.6cm,minimum height=1.4cm,font=\small,text=TextGray,align=center] at (0,1) {\textbf{提摩太後書}\\盡忠\\{\footnotesize 神的託付（4 章）}};
  \node[draw=ChapterGreen,fill=ScriptureBg,rounded corners,minimum width=3.6cm,minimum height=1.4cm,font=\small,text=TextGray,align=center] at (4.2,1) {\textbf{提多書}\\執行\\{\footnotesize 神的恩典（3 章）}};
  \draw[->,ScriptureGold,thick] (-2.3,1) -- (-1.9,1);
  \draw[->,ScriptureGold,thick] (1.9,1) -- (2.3,1);
  \node[draw=ScriptureGold,fill=ApplicationBg,rounded corners,minimum width=8cm,font=\small\bfseries,text=CommentaryBrown,align=center] at (0,-1) {神的國放在第一位\\{\footnotesize 整理檔所記 2024/5/23}};
\end{tikzpicture}
\end{center}
\cleardoublepage

% Copyright page
\thispagestyle{empty}
\vspace*{\fill}
\begin{flushleft}
\small\color{TextGray}

$if(copyright)$
$copyright$
$else$
\textbf{盡職：三提研讀 / Fulfilling My Ministry: The Pastoral Epistles}\\[0.8em]

Copyright \copyright\ \the\year\ $if(author)$$author$$endif$\\
All rights reserved.\\[0.8em]

\textbf{聖經版本 / Bible Versions}\\
中文：和合本 (CUV)\\
English: New American Standard Bible 1995 (NASB)\\[0.8em]

\textbf{主要參考資料 / Primary Sources}\\
\textbullet\ John Chrysostom - Homilies on First and Second Timothy, Titus\\
\textbullet\ John Calvin - Commentaries on the Epistles to Timothy, Titus, and Philemon\\
\textbullet\ G. Campbell Morgan - Living Messages of the Books of the Bible\\
\textbullet\ John MacArthur - Grace To You (gty.org)\\[0.8em]

本書為三書精讀項目成果之一。\\
Part of the Three Books Deep Reading Project.
$endif$

\end{flushleft}
\cleardoublepage

% Table of contents
\pagestyle{fancy}
{\color{ChapterGreen}\tableofcontents}
\cleardoublepage

%% --------------------------------------------
%% MAIN MATTER
%% --------------------------------------------
\mainmatter

$body$

%% --------------------------------------------
%% CLOSING COLOPHON — kept separate and short on purpose; appears
%% before the back cover so the back cover is the true final page
%% --------------------------------------------
\backmatter
\thispagestyle{empty}
\pagestyle{empty}
\vspace*{\fill}
\begin{center}
\coveremblem[ScriptureGold]

\vspace{0.5cm}

\fleuron\hspace{0.3cm}{\color{ScriptureGold}\rule{1.3in}{0.4pt}}\hspace{0.3cm}\fleuron

\vspace{1cm}

{\small\itshape\color{CommentaryBrown} 願主與你的靈同在。願恩惠常與你們同在！}\\[0.4em]
{\baskervillefont\footnotesize\itshape\color{LightGray} "The Lord be with your spirit. Grace be with you." --- 2 Timothy 4:22}

\vspace{1.2cm}

{\itshape\normalsize\color{CommentaryBrown} 你看見耶穌了嗎？}\\[0.3em]
{\baskervillefont\itshape\small\color{LightGray} Have you seen Jesus?}

\vspace{1.4cm}

{\color{ScriptureGold}\rule{0.9in}{0.4pt}}

\vspace{0.5cm}

{\footnotesize\color{LightGray} Three Books Deep Reading \& Publishing}\\
{\footnotesize\color{LightGray} 三書精讀出版系統}

\vspace{0.3cm}

{\footnotesize\color{LightGray} Soli Deo Gloria --- 唯獨榮耀神}
\end{center}
\vspace*{\fill}
\clearpage

%% --------------------------------------------
%% BACK COVER — full-bleed, light-on-dark, mirrors the front cover;
%% the true final page of the book
%% --------------------------------------------
\CoverBackground
\CoverBorder
\thispagestyle{empty}
\pagestyle{empty}
\color{CoverCream}
\vspace*{0.4cm}
\begin{center}
{\Large\itshape\color{CoverGoldBright} τὴν διακονίαν σου πληροφόρησον}\\[0.1cm]
{\itshape\small\color{CoverMuted} {\baskervillefont "Fulfill your ministry"} · 盡你的職分 (2 Timothy 4:5)}

\vspace{0.4cm}

\fleuron[CoverGoldBright]\hspace{0.25cm}{\color{CoverGoldBright}\rule{1.8in}{0.4pt}}\hspace{0.25cm}\fleuron[CoverGoldBright]

\vspace{0.4cm}

{\large\bfseries\color{CoverCream} 關於本書}\qquad{\baskervillefont\itshape\large\color{CoverGoldBright} About This Book}

\vspace{0.4cm}

\begin{minipage}{5in}
\small\color{CoverCream}
提摩太前書、提摩太後書、提多書合稱「三提」，是保羅寫給兩位年輕同工的三封信，回答同一個問題：人怎樣在神面前盡自己的職分？本書逐章研讀三卷書共十三章，以「啟示的次序」為骨幹：神先救、先召、先託付；祂的恩典顯明在先，然後教導人行善；盡職的人活在兩次顯現之間，守住所託付的，直到祂再顯現。整合老弟兄查經教導法、屈梭多模與加爾文的歷代注疏、G. Campbell Morgan 的全卷信息，以及 John MacArthur 逐節解經講道（gty.org）。

\vspace{0.3cm}

{\baskervillefont\color{CoverCream}\lettrine[lines=3,findent=2pt,nindent=2pt]{\color{CoverGoldBright}T}{}\ he three Pastoral Epistles answer one question: how does a person fulfill the ministry received from God? This study of all thirteen chapters follows the order in which God reveals Himself in these letters: He saves, calls and entrusts first; His grace appears before it teaches people to do good; and the minister serves between two appearings, guarding what was entrusted until He appears again. It draws on the Elder Brother's method of Bible study, Chrysostom and Calvin, G. Campbell Morgan, and John MacArthur's exposition (gty.org).}
\end{minipage}

\vspace{0.4cm}

{\small\bfseries\color{CoverCream} 三卷：神的次序}\qquad{\baskervillefont\itshape\small\color{CoverGoldBright} Three Volumes of God's Order}

\vspace{0.3cm}

\begin{minipage}{4.7in}
\small\color{CoverCream}
\begin{tabular}{@{}cp{3.4in}l@{}}
卷一 & 神的家 \textit{\baskervillefont\color{CoverCream} The household of God} & {\tiny\color{CoverMuted} 1 Timothy 1–6}\\[0.25em]
卷二 & 神的託付 \textit{\baskervillefont\color{CoverCream} What was entrusted} & {\tiny\color{CoverMuted} 2 Timothy 1–4}\\[0.25em]
卷三 & 神的恩典 \textit{\baskervillefont\color{CoverCream} Grace that appeared and teaches} & {\tiny\color{CoverMuted} Titus 1–3}\\
\end{tabular}
\end{minipage}

\vspace{0.4cm}

{\color{CoverGoldBright}\rule{2.3in}{0.6pt}}

\vspace{0.25cm}

{\normalsize\itshape\color{CoverCream} 從此以後，有公義的冠冕為我存留……也賜給凡愛慕他顯現的人。}\\
{\baskervillefont\footnotesize\itshape\color{CoverMuted} "...and not only to me, but also to all who have loved His appearing." --- 2 Timothy 4:8}

\vspace{0.25cm}

{\color{CoverGoldBright}\rule{2.3in}{0.6pt}}

\vspace{0.35cm}

{\footnotesize\color{CoverMuted} \S\ Pastoral Epistles Edition v1.0 \S\ 2026 \S}
\end{center}

\end{document}
'''
open(DST, 'w', encoding='utf-8').write(head + '\n' + TAIL.lstrip('\n'))
print('wrote', DST, len((head + TAIL).split('\n')), 'lines')
