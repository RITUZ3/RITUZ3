# «Чип» — раскадровка (20 секунд)

**Формат:** вертикальный 9:16, 24 fps, 14 кадров
**Логлайн:** чип не стирает чувства, а только откладывает их. В 03:00 приходит весь долг сразу.

## Как генерировать

1. **Модель:** Seedance 2.5, режим `omni_reference`, 9:16, 1080p.
2. **Лицо героини** берётся строго с видео-референса `face_reference.mp4` (13.8 с, 1080p). Он прикладывается к каждому кадру с ней как `video_references`. В промпте она называется «the woman from the reference video», черты лица текстом не описываются: только волосы, одежда и чип.
3. **Волосы светлые, длинные. Одежда стильная** у обоих.
4. **Героя** после кадра 1 берём из готового кадра 1 как `image_references`, чтобы его лицо не менялось.
5. Seedance принимает один промпт на клип: Image prompt и Motion prompt ниже склеиваются в один (сначала кадр, потом действие). Минимальная длина клипа 4 секунды, лишнее обрезается при монтаже.
6. Промпты на английском: модели понимают их точнее. **Русский текст** (уведомление, цифры часов) надёжнее добавить при монтаже.

## Обзор

| # | Время | Длит. | План | Что в кадре |
|---|---|---|---|---|
| 1 | 0:00–0:01.5 | 1.5 с | через её плечо | Он в дверях с сумкой: «Я ухожу» |
| 2 | 0:01.5–0:03 | 1.5 с | крупный, профиль | Она касается чипа, янтарный → голубой, лицо разглаживается |
| 3 | 0:03–0:05 | 2.0 с | средне-крупный, анфас | «Ок. Ключи оставь на тумбочке» |
| 4 | 0:05–0:06 | 1.0 с | средне-крупный | Его шок |
| 5 | 0:06–0:07 | 1.0 с | деталь | Ключи на тумбочке, дверь закрывается |
| 6 | 0:07–0:09 | 2.0 с | средний, сбоку | Она моет чашку, сухие глаза |
| 7 | 0:09–0:10 | 1.0 с | средний | Работа: уверенная презентация |
| 8 | 0:10–0:11 | 1.0 с | средний | Спортзал: беговая дорожка |
| 9 | 0:11–0:12 | 1.0 с | средний | Вечер: ресторан, смех с подругами |
| 10 | 0:12–0:14 | 2.0 с | деталь | SMS от него: «Ты даже не заплакала.», она смахивает его |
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

**Реализм — главный критерий.** Картинка должна выглядеть как кадр из настоящего фильма, а не как нейросеть. В конец каждого промпта добавляется блок:
```
Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores and fine facial hair, no beauty filter, no retouching, no plastic or waxy skin. Realistic eyes with natural moisture, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```
Чип тоже должен выглядеть правдоподобно, как настоящий медицинский имплант, а не неоновая игрушка:
```
The chip looks like a real small medical implant: matte metal set flush into the skin, with a natural skin edge around it; its LED is dim and subtle, not neon.
```

**Постоянство деталей.** Мелочи, которые сразу бросаются в глаза, не должны меняться между кадрами:
- **Ногти:** длинные, миндалевидные, молочно-белые, как в кадре 2. Одинаковые во всех кадрах.
- **Лицо:** строго по видео-референсу, ничего не менять. **Зубы:** ровные, красивые, естественно белые.
- **Серьги:** те же маленькие серьги, что в кадре 2.
- **Фигура:** красивая, подтянутая, «песочные часы»: тонкая талия, округлые бёдра и ягодицы. В промпте: `She has a beautiful slim, toned hourglass figure: a narrow waist and full, rounded hips and glutes.`
- **Одежда вне дома** подчёркивает фигуру, но стильно: пиджак по талии, облегающий спортивный комплект, приталенное платье.
- **Чип:** точно такой, как в кадре 2. Маленький серебристый диск на левом виске с кольцевым светодиодом, того же размера, формы и на том же месте.
- **Одежда дома:** та же шёлковая блуза цвета слоновой кости (кадры 2, 3, 6, 11, 13). **Новая одежда только вне дома:** работа, спортзал, подруги (кадры 7–9).
- **Он:** то же пальто, водолазка и сумка, что в кадре 1.

Как этого добиться: в каждый кадр с ней прикладываются **два референса**: видео лица (`face_reference.mp4`) и готовый кадр 2. В кадры с ним прикладывается готовый кадр 1.

---

## Референсы (сделать один раз)

### Она
**Лицо строго по видео-референсу:** черты лица не меняются ни в одном кадре. **Волосы светлые, длинные. Одежда стильная.**
```
Character reference sheet, photorealistic. The woman from the attached face reference: keep her facial features exactly the same (face shape, eyes, nose, lips, brows, skin). Long light blonde hair falling well past her shoulders, tucked behind her left ear on one side. A small fingernail-sized round matte-silver chip embedded at her left temple, with a thin ring-shaped LED glowing soft amber. Elegant ivory silk blouse. Front view, left profile, three-quarter view, neutral studio background, soft even light.
```

### Он
```
Character reference sheet, photorealistic. A man in his early 30s, short dark hair, light stubble, tired brown eyes, tailored charcoal wool coat over a black turtleneck, black leather weekender bag on his shoulder. Front view, profile, three-quarter view, neutral studio background, soft even light.
```

### Чип (макро, два состояния)
```
Extreme macro close-up of a small round matte-silver chip embedded in the skin of a woman's left temple at the hairline, fingernail-sized, with a thin ring-shaped LED around its edge. Two variants side by side: LED glowing warm amber; LED glowing cold pale blue. Photorealistic, subtle elegant near-future design, no wires, no visible screws.
```

---

## Акт 1 · 0:00–0:03 · «Я ухожу»

### Кадр 1 · 0:00–0:01.5 · Он в дверях
**План:** через её плечо. На переднем плане размыто её спина и длинные светлые волосы, лица не видно. В фокусе он в открытой двери.
**Действие:** он стоит с сумкой на плече и говорит: «Я ухожу».
**Звук:** тихий фон квартиры, его голос.
**Настройки:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · video_references: `face_reference.mp4`

**Промпт (Seedance 2.5)**
```
Vertical 9:16 cinematic shot, 35mm film look, shallow depth of field, photorealistic, intimate drama. Evening in a stylish minimalist modern apartment, warm tungsten light from a hallway lamp. Over-the-shoulder shot from behind the woman from the reference video: she stands in the foreground, softly out of focus, seen from behind and slightly to the side, only the edge of her cheek visible; long light blonde hair falling well past her shoulders, elegant ivory silk blouse. In sharp focus in the background, a handsome man in his early 30s with short dark hair and light stubble, wearing a tailored charcoal wool coat over a black turtleneck, a black leather weekender bag over his shoulder, stands in the open front door next to a small wooden entryway console table. He looks at her with a heavy, decided expression, takes a short breath and quietly says in Russian: «Я ухожу». Static camera with subtle handheld breathing. Quiet apartment room tone, no music.
```

### Кадр 2 · 0:01.5–0:03 · Касание чипа
**План:** крупный, её левый профиль, в фокусе висок с чипом.
**Действие:** глаза блестят от слёз, губы дрожат. Она касается чипа: янтарный свет мигает и становится голубым. Лицо мгновенно разглаживается.
**Звук:** короткий электронный щелчок «выключения», после него звук становится глухим.

**Image prompt**
```
Vertical 9:16 cinematic close-up, left profile of the woman from the face reference, long light blonde hair falling well past her shoulders, tucked behind her left ear on one side, elegant ivory silk blouse. Her eyes are glassy, on the edge of tears, lips trembling. A small fingernail-sized round matte-silver chip at her left temple glows warm amber. Her index finger is raised toward it. Warm tungsten evening light, 35mm film look, very shallow depth of field, photorealistic.
```

**Motion prompt**
```
Her fingertip presses the chip at her temple. The amber LED ring flickers once and switches to a cold pale blue. Instantly her face relaxes: the tension and tears drain away, her expression becomes perfectly neutral and still. Slow push-in, no other movement.
```

> Если смена эмоции в одном кадре не получается, разбейте на два кадра: палец на чипе и уже спокойное лицо.

---

## Акт 2 · 0:03–0:09 · «Ключи оставь на тумбочке»

### Кадр 3 · 0:03–0:05 · Её ответ
**План:** средне-крупный, по грудь, анфас, камера чуть ниже глаз. Камера дальше, чем в кадре 2, поэтому после него получается смена ракурса.
**Действие:** абсолютно спокойное лицо: «Ок. Ключи оставь на тумбочке». Интонация ровная, как будто речь о продуктах. На щеках ещё следы слёз, глаза уже сухие.
**Звук:** её голос, сухой, без эха.
**Настройки:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · video_references: `face_reference.mp4` + кадр 2

**Промпт (Seedance 2.5)**
```
Vertical 9:16 cinematic medium close-up, framed from mid-chest up, the camera noticeably further back than in the second reference video and facing her from the front, slightly below eye level: a clear change of camera angle. The woman from the first reference video: keep her face and identity exactly as in it, do not change any of her facial features. She is the same woman, in the same place and moment as in the second reference video: the same evening apartment hallway with the dark wood door frame softly blurred behind her, the same lighting, the same long light blonde hair tucked behind her left ear, the same elegant ivory silk blouse, the same small earrings, the same long milky-white almond-shaped nails, and the exact same chip at her left temple: a small round matte-silver implant with a thin ring-shaped LED glowing cold pale blue, identical in size, shape and position to the end of the second reference video. Faint traces of tears are still on her cheeks, but her eyes are now completely dry and calm. Her arms hang relaxed at her sides. She looks straight at someone just off camera and says in Russian, in a flat, polite, perfectly even voice, as if talking about groceries: «Ок. Ключи оставь на тумбочке.» When she speaks, her teeth are straight, even and naturally white, beautiful and perfectly aligned. No emotion, barely any blinking, her face perfectly still. Static camera. Sound: her voice only, dry quiet room tone, no music. Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores and fine facial hair, no beauty filter, no retouching, no plastic or waxy skin. Realistic eyes with natural moisture, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```

### Кадр 2 + 3 одним планом (выбранный вариант)
Вместо склейки кадр 2 **продлевается** в Seedance 2.5 (режим `video_extension`, вперёд, 4 с). Получается один непрерывный план на 8 секунд: слёзы, касание чипа, рука опускается, она поворачивается и говорит реплику. Средне-крупный кадр 3 выше остаётся запасным вариантом для монтажа.

**Настройки:** Seedance 2.5 · video_extension · forward · 4 с · 1080p · со звуком · video_references: кадр 2

**Промпт (Seedance 2.5)**
```
Continue this exact shot seamlessly from its last frame, with no cut: the same camera, the same three-quarter left profile framing, the same slow push-in continuing, the same warm evening hallway lighting, the same woman with exactly the same face, long light blonde hair, ivory silk blouse, gold earring and long milky-white almond-shaped nails. She slowly lowers her hand from her temple. The chip at her left temple stays exactly the same, glowing cold pale blue in the same size, shape and position. Tear traces remain on her cheeks, but her face is now perfectly calm, still and emotionless, her eyes dry. She turns her head slightly toward someone just off camera and says in Russian, in a flat, polite, perfectly even voice, as if talking about groceries: «Окей. Ключи оставь на тумбочке.» When she speaks, her teeth are straight, even and naturally white. Barely any blinking. Sound: her voice only, dry muffled room tone, no music. Ultra-realistic live-action footage, natural skin texture with visible pores, no beauty filter, no plastic or waxy skin, subtle film grain, real-world practical lighting.
```

### Кадр 4 · 0:05–0:06 · Его шок
**План:** средне-крупный, он в дверном проёме.
**Действие:** он не верит своим ушам.
**Звук:** тишина, только фон.

**Image prompt**
```
Vertical 9:16 cinematic medium close-up. A man in his early 30s, short dark hair, light stubble, tailored charcoal wool coat over a black turtleneck, black leather weekender bag strap on his shoulder, standing in an apartment doorway. He stares at someone off camera in stunned disbelief, lips slightly parted, eyes searching. Cool desaturated grey-blue light, 35mm film look, shallow depth of field, photorealistic.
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

### Кадры 4 + 5 одной генерацией (выбранный вариант)
Одна генерация на 4 секунды со склейкой внутри: сначала его шок (≈ 2.7 с, через её плечо), затем деталь с ключами на тумбочке и закрывающейся дверью (≈ 1.3 с).

**Настройки:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · video_references: кадр 1

**Промпт (Seedance 2.5)**
```
Two shots joined by a hard cut, vertical 9:16. The same man, the same evening apartment and the same moment as in the reference video: short dark hair, light stubble, the same tailored charcoal wool coat over a black turtleneck, the same black leather weekender bag in his hand, the same open front door, the same small wooden entryway console table by the door, the same warm hallway lighting. Keep his face exactly as in the reference video. Shot 1, about 1.5 seconds: medium close-up of the man standing by the open front door. He stares at the woman just off camera in stunned disbelief, lips slightly parted, eyes searching her face. He freezes for a beat, then blinks and slowly exhales, his shoulders drop slightly. Shot 2, about 2.5 seconds: close-up insert of the small wooden entryway console table by the front door. His hand takes a ring of house keys out of his coat pocket and sets them down on the table; the keys clink. In the soft out-of-focus background he turns and walks out through the open door, and the door closes behind him. Static camera, focus stays on the keys. Sound: quiet room tone, the clink of the keys, the click of the door closing. No dialogue, no music. Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores, no beauty filter, no retouching, no plastic or waxy skin, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```

### Голос чипа
Seed Audio 1.0, скорость речи −15. Два голоса на выбор: Vesper и Elena.
- Кадр 2, когда огонёк становится голубым: «Чувства отключены.»
- В 03:00, перед тем как открываются глаза: «Чувства включены.»
- Титров нет: голос Vesper и цвет чипа объясняют всё без надписей.

### Кадр 6 · 0:07–0:09 · Чашка
**План:** средний, с её левой стороны, чтобы был виден чип.
**Действие:** она спокойно моет одну чашку и ставит её на сушилку. Ни одной слезинки.
**Звук:** вода и стук чашки, очень чисто и чуть громче, чем нужно. Больше ничего.

**Image prompt**
```
Vertical 9:16 cinematic medium shot from her left side. The woman from the face reference, long light blonde hair falling well past her shoulders, tucked behind her left ear on one side, elegant ivory silk blouse, stands at a minimalist kitchen sink rinsing a single white ceramic cup under running water. Her face is calm and completely dry, no tears. A small round matte-silver chip at her left temple glows cold pale blue. Clean, sterile, cool grey-blue light, 35mm film look, photorealistic.
```

**Motion prompt**
```
She calmly and precisely rinses the cup, turns it once under the water and places it upside down on the drying rack. Her face stays perfectly neutral. Slow subtle push-in toward her dry eyes.
```

---

### Кадр 6 (выбранный вариант)
**Настройки:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · video_references: `face_reference.mp4` + продолжение кадра 2

**Промпт (Seedance 2.5)**
```
Vertical 9:16 cinematic medium shot from her left side, the same evening a few minutes later. The woman from the first reference video: keep her face and identity exactly as in it, do not change any of her facial features. Everything else exactly as in the second reference video: the same long light blonde hair tucked behind her left ear, the same elegant ivory silk blouse, the same gold earring with a small round pendant, the same long milky-white almond-shaped nails, and the exact same chip at her left temple, glowing cold pale blue, identical in size, shape and position. She stands alone at the sink of a stylish minimalist modern kitchen in the same apartment, lit by cool white under-cabinet lights, a dark evening window behind. Under running water she calmly and precisely rinses a single white ceramic coffee cup with both hands, turns it once, and places it upside down on the drying rack. Her cheeks are dry, no tears, her expression perfectly calm, neutral and still. Slow subtle push-in toward her face. Sound: running water, the soft clink of the cup on the rack, muffled quiet room tone. No dialogue, no music. Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores, no beauty filter, no retouching, no plastic or waxy skin, realistic hands with five natural fingers each, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```

## Акт 3 · 0:09–0:14 · Идеальный день

Монтаж быстрый, свет яркий и чуть пересвеченный, как в рекламе. Картинка слишком идеальная, чтобы быть настоящей. Чип весь день голубой.

### Кадр 7 · 0:09–0:10 · Работа
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long light blonde hair falling well past her shoulders, tucked behind her left ear on one side, a tailored cream blazer over a silk top, confidently presents to colleagues in a sunlit glass office; colleagues nod and smile. A small round matte-silver chip at her left temple glows cold pale blue. High-key, slightly overexposed, polished commercial look, photorealistic.
```

**Motion prompt**
```
She gestures at a screen with assured ease, a colleague nods approvingly. Quick, smooth dolly move.
```

### Кадр 8 · 0:10–0:11 · Спортзал
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long light blonde hair in a low ponytail, a sleek black designer sports set, running on a treadmill in a bright modern gym with floor-to-ceiling windows, steady and effortless, perfectly focused. A small round matte-silver chip at her left temple glows cold pale blue. High-key, slightly overexposed, polished commercial look, photorealistic.
```

**Motion prompt**
```
She runs at a steady, even pace, breathing calmly, no sign of strain. Camera tracks slightly sideways.
```

### Кадр 9 · 0:11–0:12 · Подруги
**Image prompt**
```
Vertical 9:16 bright cinematic shot. The woman from the face reference, long light blonde hair falling well past her shoulders, tucked behind her left ear on one side, an elegant black slip dress, laughing with two girlfriends at a sunny café table with drinks. A small round matte-silver chip at her left temple glows cold pale blue. Golden afternoon light, high-key, polished commercial look, photorealistic.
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

> **Заменено** (см. «Кадры 9 + 10: ресторан и SMS»): вместо системного уведомления о 03:00 приходит SMS от него.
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

### Кадры 7–10 одной генерацией (выбранный вариант)
Одна генерация на 6 секунд со склейками. Склейки на 1.42 с, 3.42 с и 4.83 с: офис 1.4 с · спортзал 2.0 с · кафе 1.4 с · телефон 1.2 с. Текст уведомления накладывается при монтаже поверх плашки на экране.

**Настройки:** Seedance 2.5 · omni_reference · 6 с · 1080p · 9:16 · со звуком · video_references: `face_reference.mp4` + продолжение кадра 2

**Промпт (Seedance 2.5)**
```
Four short shots joined by hard cuts, vertical 9:16, one bright 'perfect day' montage on the next day. The woman from the first reference video in every shot: keep her face and identity exactly as in it, do not change any of her facial features. In every shot she has the same long light blonde hair, the same gold earring with a small round pendant, the same long milky-white almond-shaped nails, and the exact same chip at her left temple as in the second reference video, glowing cold pale blue, identical in size, shape and position. She has a beautiful slim, toned hourglass figure: a narrow waist and full, rounded hips and glutes. Her expression is pleasant and composed, but strangely flat. Shot 1, about 1.5 seconds: a sunlit glass office in the daytime. Wearing a tailored black blazer cinched at the waist over a white silk top and high-waisted black trousers, hair loose, she confidently presents to colleagues, gesturing at a screen; the colleagues nod and smile. Smooth sideways dolly. Shot 2, about 1.5 seconds: a bright modern gym with floor-to-ceiling windows. Wearing a fitted black designer sports set, a cropped top and high-waisted leggings, hair in a sleek high ponytail, she runs on a treadmill at a steady, effortless pace, seen from the side. Shot 3, about 1.5 seconds: a sunny cafe terrace in golden afternoon light. Wearing an elegant fitted black satin slip dress and a thin gold necklace, hair loose, she laughs with two girlfriends over drinks, head tilted back. Shot 4, about 1.5 seconds: close-up insert of a smartphone lying face up on the same cafe table next to a glass of iced coffee. Its lock screen lights up with a single small system notification banner with a tiny round chip icon; the banner text area is blank. Her fingertip with a long milky-white almond-shaped nail casually swipes it away. Bright high-key light, slightly overexposed, polished commercial look. Sound: light ambient sound of each place, no dialogue, no music. Ultra-realistic live-action footage, shot on ARRI Alexa. Natural skin texture with visible pores, no beauty filter, no retouching, no plastic or waxy skin, realistic hands with five natural fingers each, natural micro-expressions, subtle film grain, true-to-life colors.
```

### Кадры 9 + 10: ресторан и SMS (выбранный вариант)
Кафе и платье-комбинация из монтажа 7–10 заменены. Теперь вечер в ресторане с двумя подругами, на ней чёрное облегающее закрытое платье. Телефон показывает **SMS от него**, системного уведомления о 03:00 нет (вариант «Б»): зритель узнаёт о 03:00 из финала.

- **Генерация:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · 64 кредита. video_references: `face_reference.mp4` + продолжение кадра 2. Job `8ae5b0ef-716f-49c1-96fb-56dc4f85774f`.
- **Склейка внутри клипа** на 1.875 с: ресторан 1.9 с, затем телефон 2.1 с.
- **SMS** нарисовано и вклеено в плашку на экране при постобработке (модель пишет буквы кашей):
  - **отправитель:** «Любимый ❤»;
  - **текст:** «Ты даже не заплакала.»;
  - **время:** «сейчас»;
  - **иконка:** круглый аватар «Л» со значком «Сообщений».
- **Как вклеено:**
  - перспектива по плашке экрана, свет и цвет взяты с экрана;
  - глубина резкости: левый край резче;
  - палец проходит поверх плашки;
  - своя анимация: плашка появляется и при смахивании уезжает вверх и тает.
- **Наезд и удержание:** цифровой наезд на телефон до 2.2×, чтобы текст читался. Момент, пока плашка видна без пальца, растянут с 0.75 до ~1.7 с.
- **Файлы:** `shot09_10_rest_sms.mp4` (5.1 с: ресторан + телефон), `shot10_phone_sms.mp4` (3.2 с, только телефон).

**Промпт (Seedance 2.5)**
```
Two shots joined by a hard cut, vertical 9:16, the evening of the same 'perfect day'. The woman from the first reference video: keep her face and identity exactly as in it, do not change any of her facial features. The same long light blonde hair worn loose, the same gold earring with a small round pendant, the same long milky-white almond-shaped nails, and the exact same chip at her left temple as in the second reference video, glowing cold pale blue, identical in size, shape and position. She has a beautiful slim, toned hourglass figure: a narrow waist and full, rounded hips and glutes. She wears an elegant black figure-hugging midi dress with a high neck and long sleeves, fully closed. Shot 1, about 2 seconds: an upscale restaurant in the evening, warm candlelight, soft bokeh of warm lights behind. She sits at a table with two girlfriends over dinner and wine; the friends laugh and she laughs along with her head tilted back, a perfect laugh. Slow push-in. Shot 2, about 2 seconds: close-up insert of her smartphone lying face up on the same restaurant table next to a glass of red wine, candlelight reflecting on it. The phone shows a plain dark lock screen; a blank light-grey notification banner with no text slides in at the top. After a beat, her fingertip with a long milky-white almond-shaped nail casually swipes it away without hesitation. Static camera. Warm, polished, high-end look. Sound: soft restaurant ambience, laughter, clinking glasses, a quiet message notification sound. No dialogue, no music. Ultra-realistic live-action footage, shot on ARRI Alexa. Natural skin texture with visible pores, no beauty filter, no retouching, no plastic or waxy skin, realistic hands with five natural fingers each, natural micro-expressions, subtle film grain, true-to-life colors.
```

> В ресторане серьги получились золотыми кольцами, а не с круглой подвеской. Вне дома это допустимо: образ другой.

## Акт 4 · 0:14–0:20 · 03:00

Музыка обрывается на склейке 0:14. Дальше тишина.

### Кадр 11 · 0:14–0:15.5 · Она спит
**План:** общий, сверху над кроватью.
**Действие:** она спокойно спит, вторая подушка пустая. В темноте светится только голубой огонёк на виске.
**Звук:** тишина, еле слышный гул холодильника.

**Image prompt**
```
Vertical 9:16 cinematic wide shot from above the bed. A dark bedroom at night, cold blue moonlight through sheer curtains. The woman from the face reference, with long light blonde hair, sleeps peacefully, lying on her right side on one half of a double bed, her left temple facing up. The other pillow is empty and untouched. A tiny cold pale blue LED glows at her left temple in the dark. Low-key, deep shadows, 35mm film look, photorealistic.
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
Vertical 9:16 extreme close-up of a sleeping face of the woman from the face reference on a pillow in a dark bedroom at night, eyes closed, long light blonde hair spread over the pillow, lying on her right side. A small round matte-silver chip at her left temple glows cold pale blue, the only light in the frame. Low-key, deep shadows, photorealistic.
```

**Motion prompt**
```
The LED at her temple flickers and switches from cold blue to warm amber, casting a faint warm glow on her skin. A beat later her eyes snap wide open, staring into the dark as everything hits her at once. Static camera.
```

### Кадры 11 + 13 одной генерацией (выбранный вариант)
Одна генерация на 4 секунды со склейкой примерно на 2.0 с: общий план спальни (она спит) → очень крупно лицо, чип из голубого становится янтарным, глаза распахиваются. Часы (кадр 12) вставляются между ними при монтаже. Ночью на ней шёлковая пижама цвета слоновой кости, в тон домашней блузе.

**Настройки:** Seedance 2.5 · omni_reference · 4 с · 1080p · 9:16 · со звуком · video_references: `face_reference.mp4` + продолжение кадра 2

### Кадр 12: часы (выбранный вариант)
Две картинки GPT Image 2.6 (0.75 кредита каждая): сначала 02:59, затем та же картинка с изменёнными цифрами на 03:00. Собраны в клип на 1.5 с: 02:59 идёт 0.9 с, затем 03:00 0.6 с, с медленным наездом.

### Кадр 14 · 0:18.5–0:20 · Чёрный экран
**Генерировать не нужно.** Чёрный экран. Примерно 0.3 секунды полной тишины, затем один сдавленный всхлип. Дальше снова тишина до конца.

---

## Черновой монтаж v1 (собран)
Файл `chip_roughcut_v2.mp4`: 27.5 с, 1080×1920, 24 к/с, громкость −14 LUFS (норма для Reels/TikTok). **Без титров:** подписи `ЧУВСТВА: ВЫКЛ/ВКЛ` убраны по решению автора, смысл передают голос чипа и цвет чипа. (v1 был с подписями.)

| Таймкод | Кадр | Источник (с) | Звук / графика |
|---|---|---|---|
| 0:00.0–0:01.7 | 1 · он в дверях | shot01 1.83–3.54 | «Я ухожу» |
| 0:01.7–0:09.7 | 2+3 · чип, «Окей. Ключи оставь на тумбочке» | shot02 + продолжение, 0–8.0 | голос чипа (Vesper) «Чувства отключены.» в 0:03.3 |
| 0:09.7–0:12.3 | 4+5 · его шок, ключи, дверь | shot04_05 1.08–3.71 | приглушённый звук |
| 0:12.3–0:13.8 | 6 · чашка | shot06 0.5–2.0 | приглушённый звук |
| 0:13.8–0:15.1 | 7 · офис | shot07_10 0.08–1.38 | |
| 0:15.1–0:16.4 | 8 · спортзал | shot07_10 1.46–2.71 | |
| 0:16.4–0:20.8 | 9+10 · ресторан, SMS | shot09_10_rest_sms 0.71–5.08 | |
| 0:20.8–0:22.3 | 11 · она спит | shot11_13 0.58–2.12 | тишина комнаты |
| 0:22.3–0:23.8 | 12 · часы 02:59 → 03:00 | shot12_clock | голос чипа «Чувства включены.» в 0:23.25, ровно на 03:00 |
| 0:23.8–0:25.7 | 13 · чип янтарный, глаза | shot11_13 2.13–4.04 | её вдох |
| 0:25.7–0:27.5 | 14 · чёрный | — | пауза 0.5 с, вдох и один всхлип (Epidemic Sound) |

- **Голос чипа:** Vesper, срез низов и лёгкое «системное» эхо.
- **Титров нет.** Текст на экране только внутри кадра: SMS на телефоне и цифры часов.
- **Пока нет:** музыки для монтажа 7–10 и цветокоррекции по актам.

## Версия для публикации v3 (с музыкой)
Файл `chip_v3_music.mp4`: 26.7 с, 1080×1920, −14 LUFS. Картинка взята из 4K-версии автора (апскейл и цвет), сведена в 1080p. Без титров, без генерации: музыка из лицензионного каталога Epidemic Sound через Higgsfield.

- **Крючок:** ролик начинается сразу с «Я ухожу» (реплика на 0:00.3), первые 0.55 с срезаны.
- **Петля:** после всхлипа 0.25 с чёрного, ролик закольцовывается обратно на «Я ухожу».
- **Музыка по сюжету:**
  - 0:00–0:02.6: тема (оркестр, пианино, хор, «Musical, Loop, Orchestra, Piano, Choir, Sentimental»). Под «Я ухожу» тише;
  - 0:02.6, касание чипа: тема глохнет, как под водой (срез верхов), и уходит к 0:09.6. Чувства выключены;
  - 0:09.2–0:13.3: почти тишина: шок, ключи, кухня;
  - 0:13.3–0:20.2: «идеальный день» под бодрое пианино с битом («Musical, Loop, Beat, Piano, Straight, Logo»), резкий обрыв на склейке в ночь;
  - 0:20.2–0:22.6: тишина комнаты, часы;
  - 0:22.6–0:25.2: «Чувства включены», затем нарастание («Designed, Riser, Piano Convergence, Epic, Long Tail 01») до пика на янтарном чипе и открытых глазах;
  - 0:25.2: обрыв в тишину, на 0:25.7 один всхлип.
- **Голос и реплики:** исходные реплики, голос чипа Vesper, всхлип; ключевые места на 6–12 дБ громче музыки.

## Короткая версия v4 (под ленту, 17.75 с)
Файл `chip_v4_short.mp4`. v3 не набирала просмотры: первый кадр (он в дверях, общий план) пролистывают, 27 с слишком долго для нового аккаунта.

- **Первый кадр:** её слёзы и светящийся чип. «Я ухожу» звучит за кадром на 0:00.1.
- **Склейка через его реакцию:** вместо 2 с тишины в непрерывном плане — его шок, затем её «Окей. Ключи оставь на тумбочке».
- **Убраны:** кухня и общий план спальни. Офис, зал и ресторан по 0.8–1 с.
- **SMS:** держится ~2 с.
- **Петля:** конец (всхлип на чёрном) переходит в начало (её слёзы).

| Время | Кадр | Звук |
|---|---|---|
| 0:00.0 | её слёзы, чип | «Я ухожу» за кадром, тема; «Чувства отключены» в 0:01.6, тема глохнет |
| 0:03.4 | его шок | приглушённая тема |
| 0:04.4 | «Окей. Ключи оставь на тумбочке» | |
| 0:06.7 | ключи, дверь | почти тишина |
| 0:07.8 | офис → зал → ресторан → SMS | бодрое пианино с битом, обрыв в 0:13.4 |
| 0:13.4 | часы 02:59 → 03:00 | тишина; «Чувства включены» в 0:14.3, нарастание |
| 0:14.9 | чип янтарный, глаза | пик нарастания |
| 0:16.6 | чёрный | тишина, всхлип в 0:16.9 |

## Монтаж и постпродакшн

- **Текст:** только внутри кадра: SMS от него в кадре 10 (уже вклеено) и цифры часов. Титров нет.
- **Реплики:** «Я ухожу» (кадр 1, можно голосом без синхронизации губ) и «Ок. Ключи оставь на тумбочке» (кадр 3, с lip-sync).
- **Цвет:** тёплый (0–3) → холодный (3–9) → пересвеченный (9–14) → ночь (14–18.5) → чёрный.
- **Звук:** глухой мир после чипа, музыка только в кадрах 7–10 с резким обрывом, всхлип на чёрном.

## Объём генерации

- **Изображения:** 3 референса + 14 стартовых кадров (кадры 1–11 и 13, плюс 2 для часов) = 17.
- **Видео:** 12 клипов (кадры 1–11 и 13), каждый минимальной длины.
- **Звук:** 2 реплики, всхлип, сигналы чипа, музыка для монтажа в кадрах 7–10.
