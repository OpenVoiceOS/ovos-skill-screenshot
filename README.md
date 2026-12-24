# Screenshot Skill
<!-- agent-hint
covers: what the screenshot skill does, how to install it, what to say and its setting
source: __init__.py, locale/en-US/, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) skill takes a screenshot when you ask for it by voice. It saves a PNG file and tells you the result.

## Install

```bash
uv pip install --prerelease=allow ovos-skill-screenshot
```

Run the command in the environment that runs OpenVoiceOS, then restart OpenVoiceOS. The command allows prereleases because the newest stable release does not have all of these commands and languages.

By default, the skill captures the screen with [mss](https://github.com/BoboTiG/python-mss), so the OpenVoiceOS process needs access to a display. mss lists Windows, macOS and Unix systems as its platforms. On a device with ovos-shell, the skill can [ask the shell for the image](docs/capture.md#capture-with-ovos-shell).

## What to say

| You say | Result | It answers |
| :--- | :--- | :--- |
| "take a screenshot" | saves an image | "screenshot taken" |
| "capture the screen" | saves an image | "screenshot taken" |
| "take a screenshot in 5 seconds" | waits 5 seconds, then saves an image | "taking a screenshot in 5 seconds", then "screenshot taken" |
| "where are my screenshots saved" | no image | "screenshots are saved to *folder*" |

Some answers have a second wording, and the skill picks one at random. When the mss capture fails, the skill says "I was unable to take the screenshot" or "screenshot failed".

Other languages work too: "tirar uma captura de tela" (pt-PT), "prendre une capture d'écran" (fr-FR), "mach einen screenshot" (de-DE).

[Voice commands](docs/voice-commands.md) lists every language. It also tells you which languages accept a delay.

## Settings

| Key | Default | Effect |
| :--- | :--- | :--- |
| `screenshots_path` | `~/Pictures/Screenshots` | the folder for the images, which the skill creates |

Put the key in `~/.config/mycroft/skills/ovos-skill-screenshot.openvoiceos/settings.json`.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Voice commands](docs/voice-commands.md) | every intent, the delay, and sentences by language |
| [Capture and bus messages](docs/capture.md) | the two capture methods, file names and bus messages |
| [OVOS technical manual](https://openvoiceos.github.io/beta-technical-manual/ecosystem-index/) | the list of OpenVoiceOS repositories, with this skill in it |

## License

[Apache License 2.0](LICENSE)
