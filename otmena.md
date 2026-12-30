# «Отмена»: раскадровка и промпты

Короткий рилс в духе антиутопии про технологии.

**Персонажи:** героиня и герой по вашим фото. Заранее сделаем им аватары (character sheet: анфас, профиль, 3/4, в полный рост), и аватары пойдут референсами в каждую генерацию. До этого промпты ниже считаются черновиком.

**Правило мира:** браслет на запястье отматывает последние 10 секунд. Отмен всего три.
**Поворот:** третья отмена не срабатывает. Его решение принято давно, и десятью секундами его не отменить.
**Закреп-вопрос:** «Какие 10 секунд своей жизни вы бы отменили?»

## Локация: ночная кухня (Muse Image 2.0, 9:16, 2K)

Сгенерированы 4 варианта, 1 кредит за все:

- №1 `121eaed4-4f1a-469c-a14c-e761d41a1d53`
- №2 `d88c99f5-5931-499d-be36-73bc33c3d33a`: самый мрачный, пол бетонный
- №3 `ea5d498a-7092-487b-8b42-004bf9463eb7`: рекомендую. Больше всего свободного пола под актёров, на него падает свет ламп, справа открытый проём в коридор для его ухода
- №4 `f07de97c-15d4-445b-bd77-163915f3664d`

## Аватары (Muse Image 2.0, 16:9, 2K)

**Героиня.** Референсы: 4 кадра из `face_reference.mp4`, загружены как media `ada31441…`, `a847f1f3…`, `9cc1977b…`, `3b33c1bf…`. Сгенерированы варианты:
1. `6e785860-006a-4de1-bca3-5d41d25161e5`
2. `a72abd3c-fe1d-4b3d-87e2-872f9556cf9c`
3. `cbcaed08-cdbb-4f40-a248-9622bdcc2b1a`
4. `2cfeaed2-a843-447e-91ad-4018cdd0f1b7`

Ближе всего к оригиналу №4 и №2. Модель немного «отглянцевала» лицо, поэтому в видео прикладываем ещё и само видео `face_reference.mp4`.

**Герой.** Референсы: 3 кадра из «Чипа», загружены как media `1bc2df47…`, `cb7fcb2a…`, `11257e5a…`. Сгенерированы варианты:
1. `24f180db-ae42-4e25-8991-45599538aa27`, ближе всего к оригиналу
2. `06996edd-9443-4f71-b722-0951a1d423fa`
3. `a8b39715-c043-4ca9-9200-aa34bdd1a006`
4. `b481e752-42c4-48d9-aabd-77fc184e3935`

## Генерация: весь ролик одним видео (Muse Video 2.0, 9:16, 12 с, 12 кредитов)

Job `836b42aa-60a8-4adf-b431-fc85bcdd0306`.

- **Референсы:** кухня №3, девушка №2, парень №4, видео `face_reference.mp4`.
- **Склейки:** 2.54 / 4.13 / 10.38 с. Дубли 2 и 3 идут одним куском без склейки.
- **Речь (проверена распознаванием):**
  - 0.0–2.1 «Лучше бы я тебя вообще не встречала!»;
  - 3.5–4.0 «Ты всегда…» звучит под крупным планом браслета;
  - 4.4–5.0 лишнее «Прости!»;
  - 7.2–7.6 «Прости»;
  - 8.2–9.9 «Я ухожу. Я давно решил».
- **План монтажа:**
  - дубль 1: 0–2.3;
  - браслет: 2.54–3.3, без голоса;
  - перемотка;
  - дубль 2: 4.13–5.7, под него переносится «Ты всегда…», лишнее «Прости!» убирается;
  - браслет повторно;
  - перемотка;
  - дубль 3: 5.8–10.3;
  - красный браслет: 10.38–12, кракозябры на экране закрываю своим текстом;
  - чёрный экран и дверь.

## Итоговый ролик: ~14 с

| Время | Что на экране | Откуда |
|---|---|---|
| 0.0–2.4 | **Дубль 1.** Кухня, ночь. Она кричит: «Лучше бы я тебя вообще не встречала!» Он вздрагивает, ему больно | Генерация 1, кадр 1 |
| 2.4–3.0 | Крупно: её палец жмёт браслет. На экране браслета «↺ −10 сек · осталось 2» | Генерация 1, кадр 2 + текст в монтаже |
| 3.0–3.6 | **Перемотка:** дубль 1 идёт назад в 4 раза быстрее, рябь, звук перемотки плёнки | Монтаж (бесплатно) |
| 3.6–5.0 | **Дубль 2.** Тот же кадр. «Ты всегда…» Она обрывает себя и снова жмёт браслет | Генерация 1, кадр 3 |
| 5.0–5.4 | Браслет «осталось 1» + перемотка | Монтаж |
| 5.4–10.5 | **Дубль 3.** Она молчит, берёт его за руку: «Прости». Он спокойно: «Я ухожу. Я давно решил». Она в панике жмёт браслет | Генерация 2 |
| 10.5–12.5 | Браслет: сбой, красным «Отмена невозможна. Решение принято 2 года назад» | Монтаж (кадр 2 повторно + текст) |
| 12.5–14.0 | Чёрный экран, за кадром хлопает входная дверь. Ролик зацикливается на первый крик | Монтаж |

**Генерируется только 11 с:** 6 с + 5 с. Перемотку, экран браслета, звук перемотки (Epidemic Sound, без генерации) и чёрный экран делаю в монтаже.

**Важно для перемотки:** камера во всех дублях стоит неподвижно на штативе. Генерация 2 начинается с первого кадра генерации 1 (`start_image`), поэтому после перемотки сцена встаёт ровно в ту же точку.

## Генерация 1: дубли 1 и 2 (6 с)

- **Модель:** Seedance 2.6, режим omni_reference, 6 с, 720p, 9:16, со звуком. 42 кредита (Flash-версия 9 кредитов).
- **Референсы (image_references):**
  1. аватар героини;
  2. аватар героя.

```
Three shots joined by hard cuts, vertical 9:16, one tense late-evening argument in a stylish minimalist modern kitchen: warm low pendant lights over a white marble island, a dark window with softly blurred city lights behind. The woman from the first reference image: keep her face and identity exactly as in it, do not change any of her facial features. Long light blonde hair worn loose, tucked behind her left ear on one side, a gold earring with a small round pendant, long milky-white almond-shaped nails. She wears a fitted cream ribbed-knit long-sleeve top with the sleeves pushed up to the elbows and high-waisted cream wide-leg lounge trousers; a beautiful slim, toned hourglass figure with a narrow waist and full, rounded hips. On her left wrist, a slim matte-black smart bracelet with a small curved glass display; the display is blank and glows soft white, with no text and no numbers. The man from the second reference image: keep his face exactly as in it, short dark hair, light stubble, a dark charcoal henley shirt. Shot 1, about 2.5 seconds: a locked-off static medium two-shot from a 45-degree angle at chest height, framed from the waist up. She stands on the left in three-quarter view and he stands on the right in three-quarter view, facing each other about an arm's length apart beside the island, both faces clearly visible. Her eyes are wet with anger; she shouts at him in Russian, her voice breaking: «Лучше бы я тебя вообще не встречала!» He flinches as if slapped, his face full of hurt. Shot 2, about 1.5 seconds: a close-up insert of her left wrist: her index finger with a long milky-white almond-shaped nail presses the small display of the black bracelet, and the display flashes bright white. Shot 3, about 2 seconds: exactly the same locked-off two-shot as the very beginning of shot 1, with the same positions, poses and expressions, as if time had been rewound. She opens her mouth and starts sharply in Russian: «Ты всегда…», then stops herself mid-word, glances down and presses the bracelet again. When she speaks, her teeth are straight, even and naturally white. Sound: their voices only, quiet kitchen room tone, the soft electronic click of the bracelet. No music. Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores, no beauty filter, no retouching, no plastic or waxy skin, realistic hands with five natural fingers each, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```

## Генерация 2: дубль 3 (5 с), после утверждения первой

- **Модель:** та же, 5 с, 720p, 9:16, со звуком. 35 кредитов (Flash около 7–8).
- **Референсы:**
  - `start_image`: первый кадр генерации 1, вырежу его и загружу;
  - `image_references`: аватары героини и героя.

```
Vertical 9:16, a single continuous locked-off static shot that starts exactly on the start frame: the same medium two-shot from a 45-degree angle, the same kitchen, light, clothes, hair, earring, nails and black bracelet. The woman from the first reference image and the man from the second reference image: keep both faces exactly as in the references. She says nothing at first. She exhales, her angry face softens, she steps closer and takes his hand in both of hers and quietly says in Russian: «Прости.» He looks at her calmly and gently, almost with pity, and says softly in Russian: «Я ухожу. Я давно решил.» Her face freezes in panic; she presses the bracelet on her left wrist again and again. When she speaks, her teeth are straight, even and naturally white. Sound: their voices only, quiet kitchen room tone, the soft clicks of the bracelet. No music. Ultra-realistic live-action footage, shot on ARRI Alexa with a 50mm lens. Natural skin texture with visible pores, no beauty filter, no plastic or waxy skin, realistic hands with five natural fingers each, natural micro-expressions, subtle film grain, true-to-life colors, real-world practical lighting.
```

## Вариант на Muse Video 2.0 (Meta)

- **Цена:** около 1 кредита за секунду. Все 11 с одной генерацией стоят 11 кредитов (на Seedance 2.6 в 720p вышло бы 77).
- **Возможности:** только 720p, длина 4–30 с, звук генерируется сразу. Референсы: до 20 картинок и до 5 видео.
- **Главное отличие:** у Muse нельзя задать стартовый кадр. Поэтому все три дубля делаем одной генерацией на 11–12 с. Камера стоит неподвижно; после каждого нажатия на браслет склейка возвращает в тот же кадр и те же позы. Мелкие расхождения прячет рябь перемотки. Плюс в том, что внутри одной генерации лица, одежда и свет совпадают сами.
- **Что ещё не проверено:** насколько точно Muse держит лицо и как он говорит по-русски. Сначала делаем один тест.
- **Аватары:** через Muse Image 2.0. Картинка 2K стоит 0.25 кредита.

## Версия 2: Seedance 2.6, одна генерация по раскадровке (15 с)

**Почему переделываем:** в версии на Muse было непонятно, кто говорит. Оба персонажа стояли в профиль в одном общем плане. Теперь у каждой реплики свой крупный план говорящего. Перемотку делаю в монтаже: те же кадры идут назад в 3–4 раза быстрее, с VHS-полосами, «◀◀» и обратным звуком. Демо: `rewind_demo.mp4`.

**Запуск:** на сайте Higgsfield, бесплатными генерациями пользователя. Через клиент Claude бесплатные генерации недоступны, а на кредиты это стоит 105.

**Настройки:** Seedance 2.6, режим с референсами, 15 с, 9:16, со звуком.

**Референсы, по порядку:**
1. Видео: `face_reference.mp4`, лицо героини.
2. Фото 1: аватар парня №4, `b481e752-42c4-48d9-aabd-77fc184e3935`.
3. Фото 2: кухня №3, `ea5d498a-7092-487b-8b42-004bf9463eb7`.

| # | Время | План | Кто говорит / что происходит |
|---|---|---|---|
| 1 | 0–2 | Её крупный план через его плечо, 85 мм | **Она:** «Лучше бы я тебя вообще не встречала!» |
| 2 | 2–3 | Его крупный план через её плечо | **Он** молча вздрагивает, ему больно |
| 3 | 3–4 | Макро: браслет | Нажатие, вспышка, кольцо света крутится назад |
| 4 | 4–5.5 | Тот же кадр, что 1 | **Она:** «Ты всегда…» и обрывает себя |
| 5 | 5.5–7.5 | Тот же кадр, что 1 | Она молчит, выдыхает, тихо: «Прости» |
| 6 | 7.5–8.5 | Крупно руки | Она берёт его за руку |
| 7 | 8.5–11 | Его крупный план через её плечо | **Он:** «Я ухожу. Я давно решил» |
| 8 | 11–12.5 | Макро: браслет | Она лихорадочно жмёт, экран мигает красным |
| 9 | 12.5–15 | Общий план кухни, 35 мм | Он отпускает её руку и уходит в тёмный коридор, она остаётся одна |

**Монтаж (~17 с):**
- кадры 1, 2, 3, затим **перемотка**: кадры 2 и 1 идут назад;
- кадр 4, повтор кадра 3, затем **перемотка**: кадр 4 идёт назад;
- кадры 5, 6, 7;
- кадр 8 с текстом «Отмена невозможна. Решение принято 2 года назад»;
- кадр 9, чёрный экран, хлопок двери, зацикливание.

```
Vertical 9:16 cinematic drama, nine shots joined by hard cuts, 15 seconds in total: one late-night argument in the kitchen from the second reference image. Copy the kitchen exactly: the white marble island, graphite cabinets, oak shelves, two low brass pendant lamps, the floor-to-ceiling window with blurred city lights, the dark doorway on the right. The woman from the reference video: keep her face and identity exactly as in it, do not change any of her facial features. Long light blonde hair worn loose, tucked behind her left ear on one side, gold earrings with a small round pendant, long milky-white almond-shaped nails, a fitted cream ribbed-knit long-sleeve top with the sleeves pushed up, high-waisted cream lounge trousers, a beautiful slim hourglass figure; on her left wrist a slim matte-black bracelet with a small glass display. The man from the first reference image: keep his face exactly as in it, short dark hair, stubble, a dark charcoal henley with the sleeves pushed up; ignore the grey backdrop and the panel layout of that image. They stand facing each other at arm's length in front of the island, under the pendant lamps.
Shot 1, 0-2 s: a static close-up of HER over his blurred shoulder, 85mm. From the very first frame she is already shouting at him in Russian, tears in her eyes, her voice breaking: «Лучше бы я тебя вообще не встречала!» Only she speaks.
Shot 2, 2-3 s: a reverse close-up of HIM over her blurred shoulder. He flinches as if slapped, his eyes hurt. He says nothing.
Shot 3, 3-4 s: an extreme macro close-up of her left wrist: her index finger presses the bracelet; the display flashes white and a thin ring of light spins backwards around its edge. No text, no numbers.
Shot 4, 4-5.5 s: exactly the same close-up of her as the first frame of shot 1, the same position and the same expression, as if time had been rewound. She starts sharply in Russian: «Ты всегда…», stops herself mid-word and presses her lips together.
Shot 5, 5.5-7.5 s: exactly the same close-up of her again, as if rewound once more. This time she says nothing at first: she exhales, her face softens, a tear runs down her cheek, and she quietly says in Russian: «Прости.»
Shot 6, 7.5-8.5 s: a close-up insert of their hands: her hand with milky-white nails and the black bracelet gently takes his hand.
Shot 7, 8.5-11 s: a close-up of HIM over her blurred shoulder. He looks at her calmly and gently, almost with pity, and says softly in Russian: «Я ухожу. Я давно решил.» Only he speaks.
Shot 8, 11-12.5 s: an extreme macro close-up of the bracelet: her trembling finger jabs it again and again; the display flickers and glitches red. No text, no numbers.
Shot 9, 12.5-15 s: a wide static shot of the whole kitchen from the corner, 35mm: he gently frees his hand, turns and walks out through the dark doorway on the right; she stays alone under the lamps, frozen.
Camera: a tripod for the close-ups, with an identical framing in shots 1, 4 and 5; an 85mm lens for the close-ups, a 100mm macro for the inserts, a 35mm lens for the wide shot. Shallow depth of field, ARRI Alexa feature-film look, fine film grain, slight halation around the lamps, muted natural colours. Light: warm tungsten from the pendant lamps on their faces, a cool blue city rim light from the window. Ultra-realistic: visible skin pores, real tears, natural micro-expressions, realistic hands with five natural fingers, real weight in every movement. When she speaks, her teeth are straight, even and naturally white. Sound: only their voices, a quiet kitchen room tone with a fridge hum and distant city traffic, the soft clicks of the bracelet, a dry electronic error buzz, his footsteps, a door closing. No music, no subtitles, no text on screen.
```
