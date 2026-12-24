# Capture and bus messages
<!-- agent-hint
covers: the two capture methods, where the images go, and the bus messages
source: __init__.py:ScreenshotSkill
generated: no
verify: python3 docs/check_examples.py
see: voice-commands.md
-->

This page tells you how the skill makes an image, where the image goes and which bus messages the skill uses.

## The two methods

The skill reads `gui.extension` from `mycroft.conf` for each screenshot.

| Value of `gui.extension` | Who makes the image |
| :--- | :--- |
| `ovos-gui-plugin-shell-companion` | ovos-shell |
| any other value, or no value | the skill, with mss |

## Capture with mss

The skill calls the `shot()` method of [mss](https://pypi.org/project/mss/), which saves the first monitor. The file name is the Unix time in seconds, with its fraction, and `.png`.

mss lists Windows, macOS and Unix systems as its platforms. The image shows a screen of the computer that runs the skill. When the capture raises an error, the skill writes it to the log and says that the screenshot failed.

## Capture with ovos-shell

The repositories of [ovos-shell](https://github.com/OpenVoiceOS/ovos-shell) and [ovos-gui-plugin-shell-companion](https://github.com/OpenVoiceOS/ovos-gui-plugin-shell-companion) are archived. Use this method only on a device that runs them. This setting in `mycroft.conf` selects it:

```json
{
  "gui": {
    "extension": "ovos-gui-plugin-shell-companion"
  }
}
```

The skill sends the folder to ovos-shell. [ovos-shell](https://github.com/OpenVoiceOS/ovos-shell/blob/master/application/qml/main.qml) starts to save an image of its main view as `screen-<hhmmss>-<ddMMyy>.png`, and replies with the file path. The reply does not wait for the save, and it does not report an error. The skill speaks when the reply arrives, so it says "screenshot taken" even when ovos-shell cannot save the file. With no reply, the skill says nothing.

![Sample image with an ovos-shell file name, screen-124907-181124](https://github.com/user-attachments/assets/dde3b4ec-33f2-4f2c-a17f-2b8550c4cc81)

## The folder

The default folder is `~/Pictures/Screenshots`. To use a different folder, set `screenshots_path` in `~/.config/mycroft/skills/ovos-skill-screenshot.openvoiceos/settings.json`:

```json
{
  "screenshots_path": "~/Pictures/OVOS"
}
```

The skill expands `~` and creates the folder when it needs it.

## Notification

After a screenshot, the skill also sends a notification to the GUI. Its text is "Screenshot saved to", then the file path. The text is in English for every language. A screen shows it only when a GUI component handles `ovos.notification.api.set`.

## Bus messages

| Message | The skill | Data | When |
| :--- | :--- | :--- | :--- |
| `ovos.display.screenshot.get` | sends it | `folderpath`, the folder for the image | a screenshot with ovos-shell |
| `ovos.display.screenshot.get.response` | listens for it | `result`, the file path | ovos-shell replies |
| `ovos.notification.api.set` | sends it | `text`, the notification text, and display options | after a screenshot |

The skill ID is `ovos-skill-screenshot.openvoiceos`.

---
[← Voice commands](voice-commands.md) · [Home](index.md)
