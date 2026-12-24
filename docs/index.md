# Screenshot Skill documentation
<!-- agent-hint
covers: the reading order of the docs and one line for each page
source: __init__.py, docs/
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

Take a screenshot on your OpenVoiceOS computer with your voice.

```mermaid
flowchart TD
    ask["You ask for a screenshot"] --> delay{"Delay in the sentence?"}
    delay -- yes --> wait["The skill waits"] --> method
    delay -- no --> method{"gui.extension selects ovos-shell?"}
    method -- yes --> shell["ovos-shell starts the capture and replies with the file path"] --> done["The skill says that the screenshot is taken"]
    method -- no --> mss["mss saves the image"] --> done
    mss -- error --> failed["The skill says that the screenshot failed"]
```

The [README](../README.md) gives the install command and the first sentences.

## Pages

| Page | What you get there |
| :--- | :--- |
| [Voice commands](voice-commands.md) | every intent, the delay, and sentences by language |
| [Capture and bus messages](capture.md) | the two capture methods, file names and bus messages |
