# «Чип» — раскадровка (20 секунд)

**Формат:** вертикальный 9:16, 24 fps, 14 кадров
**Логлайн:** чип не стирает чувства, а только откладывает их. В 03:00 приходит весь долг сразу.

## Как генерировать

1. Один раз сделать **референсы персонажей и чипа** (ниже) и закрепить их как персонажей в генераторе (в Higgsfield это Elements / Soul ID), чтобы лицо не менялось от кадра к кадру. **Лицо героини берётся строго с видео-референса**, поэтому в промптах её черты лица не описываются: только волосы, одежда и чип.
2. Для каждого кадра сгенерировать **стартовый кадр** (Image prompt), затем **анимировать его** (Motion prompt, image-to-video).
3. Модели обычно отдают клипы от 4–5 секунд. Генерируйте минимальную длину и вырезайте нужный кусок при монтаже.
4. Промпты на английском: модели понимают их точнее. **Русский текст** (уведомление, цифры часов) и **реплики** надёжнее добавить при монтаже.

## Обзор

| # | Время | Длит. | План | Что в кадре |
|---|---|---|---|---|
| 1 | 0:00–0:01.5 | 1.5 с | средне-общий | Он в дверях с сумкой: «Я ухожу» |
| 2 | 0:01.5–0:03 | 1.5 с | крупный, профиль | Она касается чипа, янтарный → голубой, лицо разглаживается |
| 3 | 0:03–0:05 | 2.0 с | крупный, анфас | «Ок. Ключи оставь на тумбочке» |
| 4 | 0:05–0:06 | 1.0 с | средне-крупный | Его шок |
| 5 | 0:06–0:07 | 1.0 с | деталь | Ключи на тумбочке, дверь закрывается |
| 6 | 0:07–0:09 | 2.0 с | средний, сбоку | Она моет чашку, сухие глаза |
| 7 | 0:09–0:10 | 1.0 с | средний | Работа: уверенная презентация |
| 8 | 0:10–0:11 | 1.0 с | средний | Спортзал: беговая дорожка |
| 9 | 0:11–0:12 | 1.0 с | средний | Смех с подругами в кафе |
| 10 | 0:12–0:14 | 2.0 с | деталь | Уведомление на телефоне, она смахивает его |
| 11 | 0:14–0:15.5 | 1.5 с | общий, сверху | Ночь, она спит, вторая подушка пустая |
| 12 | 0:15.5–0:17 | 1.5 с | деталь | Часы 02:59 → 03:00 |
| 13 | 0:17–0:18.5 | 1.5 с | очень крупный | Чип голубой → янтарный, глаза открываются |
| 14 | 0:18.5–0:20 | 1.5 с | — | Чёрный экран, один всхлип |

## Визуальные правила

**Цвет по актам**

| Время | Палитра | Смысл |
|---|---|---|
| 0–3 | тёплый вечерний свет, янтарь | чувства ещё включены |
| 3–9 | холодный, обесцвеченный серо-голубой | чувства выключены |
| 9–14 | яркий, пересвеченный «рекламный» свет | идеальная, но пустая картинка |
| 14–20 | тёмно-синяя ночь → чёрный | расплата |

Переход из тёплого в холодный в кадре 2 лучше делать цветокоррекцией, а не генерацией.

**Чип — сквозная деталь.** Маленький матово-серебристый диск на **левом** виске с кольцевым светодиодом:
- чувства включены: тёплый янтарный свет;
- чувства выключены: холодный голубой;
- в 03:00 голубой снова становится янтарным. Это рифма с кадром 2.

**Звук.** После касания чипа звук «глохнет» (срезать верха, сухой фон комнаты). В кадрах 7–10 бодрая, немного «стоковая» музыка, которая обрывается на 0:14. Финал: тишина, сигнал чипа, чёрный экран и один всхлип.

---

## Референсы (сделать один раз)

### Она
**Лицо строго по видео-референсу:** черты лица не меняются ни в одном кадре. **Волосы длинные.** Цвет волос подставим по видео.
```
Character reference sheet, photorealistic. The woman from the attached face reference: keep her facial features exactly the same (face shape, eyes, nose, lips, brows, skin). Long dark brown hair falling well past her shoulders, tucked behind her left ear on one side. A small fingernail-sized round matte-silver chip embedded at her left temple, with a thin ring-shaped LED glowing soft amber. Oversized soft grey knit sweater. Front view, left profile, three-quarter view, neutral studio background, soft even light.
```

### Он
```
Character reference sheet, photorealistic. A man in his early 30s, short dark hair, light stubble, tired brown eyes, dark navy jacket over a plain grey t-shirt, black duffel bag on his shoulder. Front view, profile, three-quarter view, neutral studio background, soft even light.
```

### Чип (макро, два состояния)
```
Extreme macro close-up of a small round matte-silver chip embedded in the skin of a woman's left temple at the hairline, fingernail-sized, with a thin ring-shaped LED around its edge. Two variants side by side: LED glowing warm amber; LED glowing cold pale blue. Photorealistic, subtle elegant near-future design, no wires, no visible screws.
```

---

## Акт 1 · 0:00–0:03 · «Я ухожу»

### Кадр 1 · 0:00–0:01.5 · Он в дверях
**План:** средне-общий, из глубины квартиры, как будто её глазами.
**Действие:** он стоит в открытой входной двери с сумкой на плече и говорит: «Я ухожу».
**Звук:** тихий фон квартиры, его голос.

**Image prompt**
```
Vertical 9:16 cinematic frame. A man in his early 30s, short dark hair, light stubble, dark navy jacket, black duffel bag over his shoulder, stands in the open front door of a small modern apartment, looking back into the hallway with a heavy, decided expression. A small wooden entryway console table stands by the door. Evening, warm tungsten light from a hallway lamp. Shot from inside the apartment, from her point of view, medium-wide. 35mm film look, shallow depth of field, photorealistic.
```

**Motion prompt**
```
He holds her gaze, takes a short breath and quietly says one short sentence. Minimal movement, static camera with subtle handheld breathing.
```

> Реплику можно наложить голосом: на средне-общем плане рот почти не виден, точная синхронизация губ не нужна.

### Кадр 2 · 0:01.5–0:03 · Касание чипа
**План:** крупный, её левый профиль, в фокусе висок с чипом.
**Действие:** глаза блестят от слёз, губы дрожат. Она касается чипа: янтарный свет мигает и становится голубым. Лицо мгновенно разглаживается.
**Звук:** короткий электронный щелчок «выключения», после него звук становится глухим.

**Image prompt**
```
Vertical 9:16 cinematic close-up, left profile of the woman from the face reference, long dark brown hair falling well past her shoulders, tucked behind her left ear on one side, grey knit sweater. Her eyes are glassy, on the edge of tears, lips trembling. A small fingernail-sized round matte-silver chip at her left temple glows warm amber. Her index finger is raised toward it. Warm tungsten evening light, 35mm film look, very shallow depth of field, photorealistic.
```

**Motion prompt**
```
Her fingertip presses the chip at her temple. The amber LED ring flickers once and switches to a cold pale blue. Instantly her face relaxes: the tension and tears drain away, her expression becomes perfectly neutral and still. Slow push-in, no other movement.
```

> Если смена эмоции в одном кадре не получается, разбейте на два кадра: палец на чипе и уже спокойное лицо.

---

## Акт 2 · 0:03–0:09 · «Ключи оставь на тумбочке»

### Кадр 3 · 0:03–0:05 · Её ответ
**План:** крупный, анфас, камера чуть ниже глаз.
**Действие:** абсолютно спокойное лицо: «Ок. Ключи оставь на тумбочке». Интонация ровная, как будто речь о продуктах.
**Звук:** её голос, сухой, без эха.

**Image prompt**
```
Vertical 9:16 cinematic close-up, frontal. The woman from the face reference, long dark brown hair falling well past her shoulders, tucked behind her left ear on one side, grey knit sweater. Her face is completely calm and emotionless, dry eyes, relaxed brow, looking straight at someone just off camera. A small round matte-silver chip at her left temple glows cold pale blue. Cool desaturated grey-blue light, apartment hallway softly out of focus behind her. 35mm film look, photorealistic.
```

**Motion prompt**
```
She says a short sentence in a flat, polite, perfectly even voice, as if talking about groceries. No emotion, barely any blinking. Static camera.
```

> Здесь нужна синхронизация губ: сгенерируйте кадр с говорящей героиней и подложите русскую реплику через lip-sync или модель с генерацией речи.

### Кадр 4 · 0:05–0:06 · Его шок
**План:** средне-крупный, он в дверном проёме.
**Действие:** он не верит своим ушам.
**Звук:** тишина, только фон.

**Image prompt**
```
Vertical 9:16 cinematic medium close-up. A man in his early 30s, short dark hair, light stubble, dark navy jacket, black duffel bag strap on his shoulder, standing in an apartment doorway. He stares at someone off camera in stunned disbelief, lips slightly parted, eyes searching. Cool desaturated grey-blue light, 35mm film look, shallow depth of field, photorealistic.
```

**Motion prompt**
```
He freezes for a beat, then blinks and slowly exhales, his shoulders drop slightly. Static camera.
```

### Кадр 5 · 0:06–0:07 · Ключи
**План:** деталь, тумбочка у входной двери.
**Действие:** его рука кладёт ключи. На размытом фоне он выходит, дверь закрывается.
**Звук:** звяканье ключей, щелчок замка.

**Image prompt**
```
Vertical 9:16 cinematic insert shot. Close-up of a small wooden entryway console table by the front door; a man's hand places a ring of house keys on it. In the soft out-of-focus background: the open front door and a dim stairwell. Cool desaturated grey-blue light, 35mm film look, shallow depth of field, photorealistic.
```

**Motion prompt**
```
The hand sets the keys down and pulls away. In the blurred background a man's figure turns and walks out through the door, and the door closes behind him. Static camera, focus stays on the keys.
```

### Кадр 6 · 0:07–0:09 · Чашка
**План:** средний, с её левой стороны, чтобы был виден чип.
**Действие:** она спокойно моет одну чашку и ставит её на сушилку. Ни одной слезинки.
**Звук:** вода и стук чашки, очень чисто и чуть громче, чем нужно. Больше ничего.

**Image prompt**
```
Vertical 9:16 cinematic medium shot from her left side. The woman from the face reference, long dark brown hair falling well past her shoulders, tucked behind her left ear on one side, grey knit sweater, stands at a minimalist kitchen sink rinsing a single white ceramic cup under running water. Her face is calm and completely dry, no tears. A small round matte-silver chip at her left temple glows cold pale blue. Clean, sterile, cool grey-blue light, 35mm film look, photorealistic.
```

**Motion prompt**
```
She calmly and precisely rinses the cup, turns it once under the water and places it upside down on the drying rack. Her face stays perfectly neutral. Slow subtle push-in toward her dry eyes.
```

---

## Акт 3 · 0:09–0:14 · Идеальный день

Монтаж быстрый, свет яркий и чуть пересвеченный, как в рекламе. Картинка слишком идеальная, чтобы быть настоящей. Чип весь день голубой.

### Кадр 7 · 0:09–0:10 · Работа
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long dark brown hair falling well past her shoulders, tucked behind her left ear on one side, crisp white shirt, confidently presents to colleagues in a sunlit glass office; colleagues nod and smile. A small round matte-silver chip at her left temple glows cold pale blue. High-key, slightly overexposed, polished commercial look, photorealistic.
```

**Motion prompt**
```
She gestures at a screen with assured ease, a colleague nods approvingly. Quick, smooth dolly move.
```

### Кадр 8 · 0:10–0:11 · Спортзал
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long dark brown hair in a low ponytail, black sports top, running on a treadmill in a bright modern gym with floor-to-ceiling windows, steady and effortless, perfectly focused. A small round matte-silver chip at her left temple glows cold pale blue. High-key, slightly overexposed, polished commercial look, photorealistic.
```

**Motion prompt**
```
She runs at a steady, even pace, breathing calmly, no sign of strain. Camera tracks slightly sideways.
```

### Кадр 9 · 0:11–0:12 · Подруги
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long dark brown hair falling well past her shoulders, tucked behind her left ear on one side, black top, laughing with two girlfriends at a sunny café table with drinks. A small round matte-silver chip at her left temple glows cold pale blue. Golden afternoon light, high-key, polished commercial look, photorealistic.
```

**Motion prompt**
```
The friends burst into laughter; she laughs along, head tilted back, a perfect laugh that stops a split second too abruptly. Slow push-in.
```

> Смех, который обрывается чуть раньше, чем надо, — тонкий намёк на то, что всё не так. Если модель его не передаст, кадр работает и без этого.

### Кадр 10 · 0:12–0:14 · Уведомление
**План:** деталь, телефон на столе в кафе.
**Действие:** экран загорается с маленьким уведомлением. Через мгновение её палец не глядя смахивает его.
**Текст (накладывается при монтаже):** «Чувства будут включены автоматически в 03:00»
**Звук:** тихий системный «дзынь», музыка продолжается.

**Image prompt**
```
Vertical 9:16 close-up insert. A smartphone lying face up on a sunny café table next to a glass of iced coffee. Its lock screen shows a single small system notification banner with a tiny round chip icon; the banner text area is clean and empty. Shallow depth of field, bright, photorealistic.
```

**Motion prompt**
```
The phone screen lights up with the notification banner. After a beat, a woman's fingertip casually swipes it away without hesitation. Static camera.
```

> Текст должен читаться не меньше 1.2–1.5 секунды до смахивания: на этой закладке держится весь финал.

---

## Акт 4 · 0:14–0:20 · 03:00

Музыка обрывается на склейке 0:14. Дальше тишина.

### Кадр 11 · 0:14–0:15.5 · Она спит
**План:** общий, сверху над кроватью.
**Действие:** она спокойно спит, вторая подушка пустая. В темноте светится только голубой огонёк на виске.
**Звук:** тишина, еле слышный гул холодильника.

**Image prompt**
```
Vertical 9:16 cinematic wide shot from above the bed. A dark bedroom at night, cold blue moonlight through sheer curtains. The woman from the face reference, with long dark brown hair, sleeps peacefully, lying on her right side on one half of a double bed, her left temple facing up. The other pillow is empty and untouched. A tiny cold pale blue LED glows at her left temple in the dark. Low-key, deep shadows, 35mm film look, photorealistic.
```

**Motion prompt**
```
Almost completely still. She breathes slowly in deep sleep. Very slow push-in.
```

### Кадр 12 · 0:15.5–0:17 · 02:59 → 03:00
**План:** деталь, электронные часы на тумбочке.
**Действие:** 02:59 сменяется на 03:00.
**Звук:** тихий щелчок смены цифр.

Сделайте **два статичных изображения** (02:59 и 03:00) с одинаковым сидом и склейте встык с лёгким цифровым наездом. Видеомодели плохо меняют цифры, поэтому здесь нужна не анимация, а монтажная склейка. Цифры можно и наложить при монтаже.

**Image prompt (вариант 1)**
```
Vertical 9:16 extreme close-up of a minimalist digital alarm clock on a dark nightstand, glowing white digits showing 02:59, everything else in deep darkness. Low-key, photorealistic.
```

**Image prompt (вариант 2)**
```
Vertical 9:16 extreme close-up of a minimalist digital alarm clock on a dark nightstand, glowing white digits showing 03:00, everything else in deep darkness. Low-key, photorealistic.
```

### Кадр 13 · 0:17–0:18.5 · Глаза
**План:** очень крупный, лицо на подушке.
**Действие:** огонёк на виске мигает и снова становится янтарным. Через мгновение её глаза резко открываются: на неё обрушивается всё сразу.
**Звук:** тонкий сигнал включения чипа, на открытии глаз — резкий вдох.

**Image prompt**
```
Vertical 9:16 extreme close-up of a sleeping face of the woman from the face reference on a pillow in a dark bedroom at night, eyes closed, long dark brown hair spread over the pillow, lying on her right side. A small round matte-silver chip at her left temple glows cold pale blue, the only light in the frame. Low-key, deep shadows, photorealistic.
```

**Motion prompt**
```
The LED at her temple flickers and switches from cold blue to warm amber, casting a faint warm glow on her skin. A beat later her eyes snap wide open, staring into the dark as everything hits her at once. Static camera.
```

### Кадр 14 · 0:18.5–0:20 · Чёрный экран
**Генерировать не нужно.** Чёрный экран. Примерно 0.3 секунды полной тишины, затем один сдавленный всхлип. Дальше снова тишина до конца.

---

## Монтаж и постпродакшн

- **Текст:** уведомление (кадр 10) и, если нужно, цифры часов (кадр 12).
- **Реплики:** «Я ухожу» (кадр 1, можно голосом без синхронизации губ) и «Ок. Ключи оставь на тумбочке» (кадр 3, с lip-sync).
- **Цвет:** тёплый (0–3) → холодный (3–9) → пересвеченный (9–14) → ночь (14–18.5) → чёрный.
- **Звук:** глухой мир после чипа, музыка только в кадрах 7–10 с резким обрывом, всхлип на чёрном.

## Объём генерации

- **Изображения:** 3 референса + 14 стартовых кадров (кадры 1–11 и 13, плюс 2 для часов) = 17.
- **Видео:** 12 клипов (кадры 1–11 и 13), каждый минимальной длины.
- **Звук:** 2 реплики, всхлип, сигналы чипа, музыка для монтажа в кадрах 7–10.
