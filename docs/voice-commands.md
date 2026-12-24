# Voice commands
<!-- agent-hint
covers: the two intents, how the skill reads a delay, and sentences by language
source: __init__.py:ScreenshotSkill, locale/
generated: no
verify: python3 docs/check_examples.py
see: capture.md
-->

This page lists what you can say and what the skill does.

## Commands

| Intent | You say | Result | It answers |
| :--- | :--- | :--- | :--- |
| `take_screenshot.intent` | "screenshot" | saves an image | "screenshot taken" |
| `take_screenshot.intent` | "grab the screen" | saves an image | "screenshot taken" |
| `take_screenshot.intent` | "screenshot the display" | saves an image | "screenshot taken" |
| `take_screenshot.intent` | "save a screenshot" | saves an image | "screenshot taken" |
| `take_screenshot.intent` | "screenshot in 10 seconds" | waits 10 seconds, then saves an image | "10 seconds and say cheese", then "screenshot taken" |
| `screenshot_location.intent` | "where do screenshots go" | no image | "screenshots are saved to *folder*" |

The templates for each intent are in `locale/<language>/<intent>`.

## Delay

The skill reads a delay from the `{delay}` slot of a template. In English, the templates with a delay are "take a screenshot in {delay} seconds" and "screenshot in {delay} seconds". They also accept "screengrab", and the first one accepts "screen shot". All templates with a delay count in seconds.

The skill uses [numtag](https://pypi.org/project/numtag/) to read the slot in the language of the request.

Examples in English:

| The slot holds | The skill does |
| :--- | :--- |
| a number in digits or words, such as "five" | waits that number of seconds |
| a fraction, such as "two and a half" | waits 2.5 seconds |
| "a couple of" | waits 2 seconds |
| two numbers, such as "two or three" | waits for the first number |
| zero, or no number | takes the screenshot at once |

For a language that numtag does not support, the skill takes the screenshot at once.

## Languages

Each sentence below is one form that the templates of that language accept.

| Language | Take a screenshot | Ask for the folder | With a delay |
| :--- | :--- | :--- | :--- |
| pt-PT | "tirar uma captura de tela" | "onde posso encontrar as capturas de tela" | not supported |
| pt-BR | "tirar uma captura de tela" | "onde estão minhas capturas de tela salvas" | "tirar uma captura de tela em 5 segundos" |
| es-CO | "haz una captura de pantalla" | "donde puedo encontrar mis capturas de pantalla" | not supported |
| fr-FR | "prendre une capture d'écran" | "ou vont les captures d'ecran" | not supported |
| it-IT | "fai uno screenshot" | "dove finiscono gli screenshot" | not supported |
| de-DE | "mach einen screenshot" | "wo finde ich meine Screenshots" | not supported |
| nl-NL | "maak een schermafbeelding" | "waar vind ik mijn schermafbeeldingen" | not supported |
| da-DK | "tag et skærmbillede" | "hvor er mine skærmbilleder gemt" | "tag et skærmbillede om 5 sekunder" |
| kab | "ṭṭef tugna n ugdil" | "anida ttṛuḥent tugniwin n ugdil" | "ṭṭef tugna n ugdil deg 5 tesdatin" |
| hi-IN | not supported | not supported | not supported |
| bn-IN | not supported | not supported | not supported |
| mwr | not supported | not supported | not supported |
| ca-ES | "fes una captura de pantalla" | "on es guarden les captures de pantalla" | not supported |
| en-US | "take a screenshot" | "where are my screenshots saved" | "take a screenshot in 5 seconds" |
| es-ES | "haz una captura de pantalla" | "donde puedo encontrar mis capturas de pantalla" | not supported |
| eu-ES | "atera pantaila-argazkia" | "non gordetzen dira pantaila-argazkiak" | not supported |
| fa-IR | "صفحه نمایش را بردارید" | "صفحه نمایش کجا ذخیره می شود" | "صفحه نمایش در 5 ثانیه" |
| gl-ES | "tirar unha captura de pantalla" | "onde podo atopar as capturas de pantalla" | not supported |
| oc-FR | "fai una captura d'ecran" | "ont se gardan las capturas d'ecran" | "captura d'ecran d'aicí a 5 segondas" |
| pl-PL | "złapać ekran" | "gdzie są zapisywane zrzuty ekranu" | "zrzut ekranu w 5 sekundy" |
| ru-RU | "Возьмите скриншот" | "где сохранены скриншоты" | "Сделай скриншот 5 секунды" |
| sv-SE | "ta en skärmdump" | "var finns mina skärmdumpar sparade" | "ta en skärmdump om 5 sekunder" |

A native speaker can correct the sentences in [OVOS Localize](https://openvoiceos.github.io/beta-technical-manual/ovos-localize-tutorial/). The files are in `locale/<language>/`.

---
[Home](index.md) · [Capture and bus messages →](capture.md)
