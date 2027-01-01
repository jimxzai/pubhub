# Gospel of John — prompts for painted illustrations

Generated from `scenes.json` by `gen-prompts.py`. Edit the JSON, not this file.

## How to use

1. Paste a scene's prompt into GPT Image or Gemini ("banana"). Ask for **1536×1024 (3:2)**; generate 2–4 candidates; pick the one whose *must-show* list is fully visible.
2. Save the pick as `illustrations/<slot>` (JPEG or PNG, ≥ 1536 px wide). Keep the original and the prompt you used.
3. `illustrations/build.sh` — a scene with art becomes the painting plus the **same live-type caption strip**; a scene without art keeps its vector drawing.
4. `python3 scripts/check-figures.py books/bible/gospel-of-john --list` — captions and Scripture words are still set in vector type and still checked.
5. Inspect the cropped art. Refresh the chapter description for any changed details and rebuild print and digital proofs. Check the finished pages.

**Never ask the generator for text.** Image models misspell Chinese and misquote verses; captions, references and titles are always typeset by the book.
**Check the picture against the passage.** The brief includes editorial framing, symbols and imagined scenery. Keep these distinct from what the passage states.
Marked **symbol / composite / tradition** scenes must stay marked in the chapter's alt text.

## Shared style block (prepended to every scene)

> Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image.

> Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene.

## Scenes

### 01-prologue — 約 1:1-14

- **Slot:** `illustrations/art/01-prologue.jpg`    **Caption (live type):** 「道成了肉身，住在我們中間」 · 約 1:1-14
- **Current text alternative:** 黑暗中有光，光下有一頂帳棚。帳棚象徵道成肉身，住在我們中間（約 1:1-14）。
- **Takeaway:** The Word is light in the darkness and 'tabernacled' among us.
- **Marking:** symbolic: light + tent

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 1:1-14): The Word is light in the darkness and 'tabernacled' among us. Must be visible: radiant light breaking into darkness; a simple tent glowing from within (v.14 'dwelt' = pitched a tent). Must NOT appear: a nativity manger or stable (not in John); any depiction of the Word's face.
```

### 01b-disciples — 約 1:35-37

- **Slot:** `illustrations/art/01b-disciples.jpg`    **Caption (live type):** 「看哪，這是神的羔羊」 · 約 1:35-37
- **Current text alternative:** 施洗約翰指向行走的耶穌，兩個門徒跟在耶穌身後（約 1:35-37）。
- **Takeaway:** Two disciples follow Jesus after hearing John's witness.
- **Marking:** the gesture is an illustration of the witness

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 1:35-37): Two disciples follow Jesus after hearing John's witness. Must be visible: John pointing toward Jesus walking away; two disciples following Jesus; a river bank. Must NOT appear: the baptism; a physical lamb or a dove.
```

### 02-cana — 約 2:6-10

- **Slot:** `illustrations/art/02-cana.jpg`    **Caption (live type):** 「誰知道酒從哪裏來？」 · 約 2:6-10
- **Current text alternative:** 左邊六口盛水的石缸，右邊一杯酒。兩幅畫並列，從用人裝水讀到管筵席的人嘗酒（約 2:6-10）。
- **Takeaway:** The servants know the source of the wine.
- **Marking:** paired details from two moments

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 2:6-10): The servants know the source of the wine. Must be visible: six large jars filled to the brim with water on the left; one cup of wine on the right. Must NOT appear: a gradual change jar by jar; extra jars.
```

### 03-nicodemus — 約 3:1-8

- **Slot:** `illustrations/art/03-nicodemus.jpg`    **Caption (live type):** 「風從哪裏來？」 · 約 3:1-8
- **Current text alternative:** 夜裏尼哥底母來見耶穌。燈和門廊是想像的布景，風紋呼應耶穌談到聖靈的話（約 3:1-8）。
- **Takeaway:** Nicodemus comes by night and hears Jesus speak about the wind.
- **Marking:** lamp and doorway are imagined, wind evokes verse 8

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 3:1-8): Nicodemus comes by night and hears Jesus speak about the wind. Must be visible: night; two men; a lantern; the suggestion of wind. Must NOT appear: daylight; a rooftop presented as fact.
```

### 04-well — 約 4:28-30

- **Slot:** `illustrations/art/04-well.jpg`    **Caption (live type):** 「她留下水罐，往城裏去」 · 約 4:28-30
- **Current text alternative:** 井旁留下水罐，婦人往城裏去，邀眾人來見耶穌（約 4:28-30）。
- **Takeaway:** The woman leaves her jar to invite the town to meet Jesus.
- **Marking:** focus on the departure

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 4:28-30): The woman leaves her jar to invite the town to meet Jesus. Must be visible: a jar left at the well in the foreground; a woman walking towards the distant town. Must NOT appear: a jar in her hand; an imagined account of her motives.
```

### 04b-nobleman — 約 4:46-54

- **Slot:** `illustrations/art/04b-nobleman.jpg`    **Caption (live type):** 「主一開口，孩子就退了熱」 · 約 4:46-54
- **Current text alternative:** 兩地同一時辰。耶穌在迦拿對父親說話，孩子在迦百農退熱。父親後來在路上才得知（約 4:46-54）。
- **Takeaway:** Jesus speaks in Cana at the hour the fever leaves the son in Capernaum.
- **Marking:** simultaneous scenes, the father learns the time later on the road

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 4:46-54): Jesus speaks in Cana at the hour the fever leaves the son in Capernaum. Must be visible: paired views at the same hour; Jesus speaking to the father on the left; a child recovering on the right. Must NOT appear: Jesus at the bedside; the father at home; a modern clock.
```

### 05-bethesda — 約 5:5-10

- **Slot:** `illustrations/art/05-bethesda.jpg`    **Caption (live type):** 「三十八年後，他拿起了褥子」 · 約 5:5-10
- **Current text alternative:** 前後兩幕。病人原先躺在褥子上，聽見耶穌的話，就拿起褥子走了（約 5:5-10）。
- **Takeaway:** The man who lay on a mat now carries it.
- **Marking:** before and after

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 5:5-10): The man who lay on a mat now carries it. Must be visible: two distinct panels; the same woven mat under a man on the left and in his arms as he walks on the right; a pool. Must NOT appear: an angel; an empty-handed figure.
```

### 06-bread — 約 6:9-13, 35

- **Slot:** `illustrations/art/06-bread.jpg`    **Caption (live type):** 「我就是生命的糧」 · 約 6:9-13, 35
- **Current text alternative:** 五個大麥餅、兩條魚在左。眾人吃飽後，餅的零碎裝滿右邊十二個籃子（約 6:9-13）。
- **Takeaway:** The five loaves and two fish and the fragments after the crowd has eaten.
- **Marking:** paired details before and after the meal

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 6:9-13, 35): The five loaves and two fish and the fragments after the crowd has eaten. Must be visible: exactly five barley loaves and two fish on the left; exactly twelve filled baskets in three rows of four on the right. Must NOT appear: extra food outside the baskets on the right.
```

### 07-tabernacles — 約 7:37-39

- **Slot:** `illustrations/art/07-tabernacles.jpg`    **Caption (live type):** 「人若渴了，可以到我這裏來喝」 · 約 7:37-39
- **Current text alternative:** 住棚節末日，耶穌站在眾人中間，高聲呼喚口渴的人到祂這裏來喝（約 7:37-39）。
- **Takeaway:** Jesus stands and calls the thirsty to come to him.
- **Marking:** festival setting, no ritual reconstruction

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 7:37-39): Jesus stands and calls the thirsty to come to him. Must be visible: Jesus standing to speak; listeners; temple court. Must NOT appear: a water ceremony; a jug in his hand.
```

### 08-light — 約 8:12

- **Slot:** `illustrations/art/08-light.jpg`    **Caption (live type):** 「我是世界的光」 · 約 8:12
- **Current text alternative:** 象徵圖。耶穌走在前面，跟從祂的人沿著光照亮的路走（約 8:12）。
- **Takeaway:** The one following Jesus walks in light.
- **Marking:** symbolic path and light

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 8:12): The one following Jesus walks in light. Must be visible: a traveller following Jesus along a bright path in the darkness. Must NOT appear: a lampstand presented as part of the scene.
```

### 09-blind — 約 9:25

- **Slot:** `illustrations/art/09-blind.jpg`    **Caption (live type):** 「從前我是眼瞎的，如今能看見了」 · 約 9:25
- **Current text alternative:** 閉眼與睜眼並列，呼應那人從前眼瞎、如今看見的見證（約 9:25）。
- **Takeaway:** The man's testimony contrasts blindness with restored sight.
- **Marking:** symbolic before and after

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 9:25): The man's testimony contrasts blindness with restored sight. Must be visible: a closed eye at left; an open eye at right. Must NOT appear: a magical sparkle; injury.
```

### 10-shepherd — 約 10:4

- **Slot:** `illustrations/art/10-shepherd.jpg`    **Caption (live type):** 「羊也跟著他，因為認得他的聲音」 · 約 10:4
- **Current text alternative:** 牧人走在羊群前頭，羊認得他的聲音，跟著他走出羊圈（約 10:3-4）。
- **Takeaway:** The sheep know the shepherd's voice and follow.
- **Marking:** parable

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 10:4): The sheep know the shepherd's voice and follow. Must be visible: open gate; shepherd in front; sheep walking in the same direction behind him. Must NOT appear: a lamb carried on his shoulders; a closed gate.
```

### 11-lazarus — 約 11:43-44

- **Slot:** `illustrations/art/11-lazarus.jpg`    **Caption (live type):** 「拉撒路出來！」 · 約 11:43-44
- **Current text alternative:** 石頭已挪開。耶穌呼喚拉撒路，拉撒路裹著布從墳墓出來（約 11:43-44）。
- **Takeaway:** Lazarus comes out still wrapped.
- **Marking:** focus on the moment before unbinding

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 11:43-44): Lazarus comes out still wrapped. Must be visible: Jesus calling; open tomb; stone aside; Lazarus with face and limbs wrapped. Must NOT appear: unbound Lazarus; night sky.
```

### 12-wheat — 約 12:12-13, 24

- **Slot:** `illustrations/art/12-wheat.jpg`    **Caption (live type):** 「若是死了，就結出許多子粒來」 · 約 12:12-13, 24
- **Current text alternative:** 並讀兩段。左邊是迎接耶穌的棕樹枝，右邊用一粒麥子落地長出麥穗，畫出祂的比喻（約 12:12-13、24）。
- **Takeaway:** The palms of welcome and the grain that falls and bears fruit.
- **Marking:** paired scene and metaphor

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 12:12-13, 24): The palms of welcome and the grain that falls and bears fruit. Must be visible: palm branches on left; a grain falling to the soil and ears of wheat on right. Must NOT appear: a crown; a horse.
```

### 13-feet — 約 13:4-5, 14

- **Slot:** `illustrations/art/13-feet.jpg`    **Caption (live type):** 「你們也當彼此洗腳」 · 約 13:4-5, 14
- **Current text alternative:** 耶穌用手巾束腰，俯身在水盆前為門徒洗腳（約 13:4-5、14）。
- **Takeaway:** The teacher washes a disciple's feet.
- **Marking:** close detail of the washing

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 13:4-5, 14): The teacher washes a disciple's feet. Must be visible: a towel at his waist; one disciple seated; two feet connected to the legs; a hand reaching a foot in the basin. Must NOT appear: extra feet; a formal altar.
```

### 14-way — 約 14:1-6

- **Slot:** `illustrations/art/14-way.jpg`    **Caption (live type):** 「我就是道路、真理、生命」 · 約 14:1-6
- **Current text alternative:** 象徵圖。一人沿著路走向亮著許多窗戶的房屋，呼應父家與道路的應許（約 14:1-6）。
- **Takeaway:** Jesus speaks about his Father's house and the way.
- **Marking:** symbol

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 14:1-6): Jesus speaks about his Father's house and the way. Must be visible: one path leading to a house with many lit windows; a traveller. Must NOT appear: a depiction of the Father; a literal map of heaven.
```

### 15-vine — 約 15:1-5

- **Slot:** `illustrations/art/15-vine.jpg`    **Caption (live type):** 「我是葡萄樹，你們是枝子」 · 約 15:1-5
- **Current text alternative:** 比喻圖。結著葡萄的枝子都連在同一株葡萄樹上（約 15:1-5）。
- **Takeaway:** The branches bear fruit while connected to the vine.
- **Marking:** vine metaphor

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 15:1-5): The branches bear fruit while connected to the vine. Must be visible: one vine; branches connected to the stem; grapes attached to the branches. Must NOT appear: floating grapes; a tree of life.
```

### 16-spirit — 約 16:13-14

- **Slot:** `illustrations/art/16-spirit.jpg`    **Caption (live type):** 「他要榮耀我」 · 約 16:13-14
- **Current text alternative:** 借用約 1:32 的鴿子象徵聖靈。下方是門徒。耶穌應許真理的聖靈要引導他們、榮耀祂（約 16:13-14）。
- **Takeaway:** The Spirit of truth will glorify Jesus.
- **Marking:** the dove borrows the image of John 1:32

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 16:13-14): The Spirit of truth will glorify Jesus. Must be visible: a white dove above a group of disciples. Must NOT appear: flames on heads; rushing wind.
```

### 17-prayer — 約 17:1, 20-21

- **Slot:** `illustrations/art/17-prayer.jpg`    **Caption (live type):** 「使他們都合而為一」 · 約 17:1, 20-21
- **Current text alternative:** 耶穌舉目向父禱告。下方的金線把信徒連在一起，象徵祂所求的合一（約 17:1、20-21）。
- **Takeaway:** Jesus prays for unity among those who believe.
- **Marking:** the line connecting the believers symbolizes unity

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 17:1, 20-21): Jesus prays for unity among those who believe. Must be visible: Jesus looking up; believers linked below. Must NOT appear: a depiction of the Father.
```

### 18-garden — 約 18:3-9

- **Slot:** `illustrations/art/18-garden.jpg`    **Caption (live type):** 「你們若找我，就讓這些人去罷」 · 約 18:3-9
- **Current text alternative:** 園中，耶穌上前回答。帶著火把來捉祂的人往後倒下（約 18:3-9）。
- **Takeaway:** Jesus steps forward and the arresting party falls back.
- **Marking:** the garden remains unnamed in John

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 18:3-9): Jesus steps forward and the arresting party falls back. Must be visible: a garden at night; torch bearers falling backwards; Jesus standing. Must NOT appear: Judas kissing Jesus; violence.
```

### 19-cross — 約 19:17-19, 25-30

- **Slot:** `illustrations/art/19-cross.jpg`    **Caption (live type):** 「成了」 · 約 19:17-19, 25-30
- **Current text alternative:** 三個十字架並立，中間的十字架上方有罪狀牌。有人站在十字架旁，耶穌說「成了」（約 19:17-19、25-30）。
- **Takeaway:** Three crosses with the inscription above the central cross.
- **Marking:** the plaque is indicated without lettering

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 19:17-19, 25-30): Three crosses with the inscription above the central cross. Must be visible: three crosses on a hill; a plaque above the central cross; people standing nearby; plain sky. Must NOT appear: darkness or stars; graphic injury; readable writing.
```

### 20-tomb — 約 20:14-16

- **Slot:** `illustrations/art/20-tomb.jpg`    **Caption (live type):** 「馬利亞！　拉波尼！」 · 約 20:14-16
- **Current text alternative:** 墳墓旁，耶穌叫馬利亞的名字。她轉過來，稱祂為拉波尼（約 20:14-16）。
- **Takeaway:** Jesus calls Mary by name and she turns to him.
- **Marking:** the moment of recognition

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 20:14-16): Jesus calls Mary by name and she turns to him. Must be visible: open tomb to the left; Mary Magdalene turning to face Jesus on the right. Must NOT appear: guards; multiple moments in one scene.
```

### 21-shore — 約 21:9, 15-17；參 18:18, 25-27

- **Slot:** `illustrations/art/21-shore.jpg`    **Caption (live type):** 「你餵養我的羊」 · 約 21:9, 15-17；參 18:18, 25-27
- **Current text alternative:** 兩處炭火並讀。左邊彼得在院裏烤火，否認是主的門徒。右邊復活的耶穌在岸上預備早飯，飯後把羊交託彼得（約 18:18、25-27，21:9、15-17）。
- **Takeaway:** Two charcoal fires recall Peter's denial and the shepherd's commission.
- **Marking:** editorial juxtaposition of chapters 18 and 21, commission after breakfast

```text
Painted devotional book illustration in the manner of rich stained-glass colour: deep navy and gold with one wine-red accent, soft painterly texture, reverent and dignified. Wide landscape composition. Faces small, turned away or in shadow; no portrait close-ups. Absolutely no text, letters, numbers, writing, signature or watermark anywhere in the image. Landscape 3:2. Keep the action in the central 55% of the height, with quiet space above and below. The caption sits outside the cropped scene. Scene (約 21:9, 15-17；參 18:18, 25-27): Two charcoal fires recall Peter's denial and the shepherd's commission. Must be visible: paired scenes; the courtyard at night on the left; the same Peter by the shore with Jesus at dawn on the right; charcoal fires in both; bread and fish on the right. Must NOT appear: a rooster by the shore; Peter walking on water.
```

## Cover windows (art only — border, title boxes and text are vector)

### cover-front

- **Slot:** `illustrations/art/cover-front-window.jpg`    **Ask for:** 1024x1536 (portrait)

```text
Gothic pointed-arch stained-glass window composition, portrait, filling the frame edge to edge with no border or frame. A great radiant sun at the top (the Word as light); a white dove descending at left; below it a true grapevine with red grape clusters and green leaves spreading across the middle; at the foot a river of living water flowing out to the viewer between green hills; golden wheat stalks at both lower corners. Thick dark lead lines between jewel-coloured glass panes. No text, no letters, no figures with faces.
```

### cover-back

- **Slot:** `illustrations/art/cover-back-window.jpg`    **Ask for:** 1024x1536 (portrait)

```text
Gothic pointed-arch stained-glass window composition, portrait, filling the frame edge to edge with no border or frame. A tall golden cross with a red inner line standing before a great rising sun with radiating amber and orange rays; at lower right an empty rock tomb with a round stone rolled aside and a white cloth on the ground; white lilies at lower left; a white dove flying at upper left. Thick dark lead lines between jewel-coloured glass panes. No text, no letters, no figures with faces.
```
