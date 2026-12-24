"""Compare the tables and examples on the pages with the source files. Exit 1 on a difference.

    python3 docs/check_examples.py

It reads the source as text. It runs no code of the skill.
"""
import ast
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LOCALE = ROOT / "locale"
README = ROOT / "README.md"
COMMANDS = ROOT / "docs/voice-commands.md"
CAPTURE = ROOT / "docs/capture.md"
PAGES = [README, *sorted((ROOT / "docs").glob("*.md"))]
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL", "da-DK", "kab",
           "hi-IN", "bn-IN", "mwr"]
UNSUPPORTED = "not supported"
errors = []
compared = 0


def check(where, expected, found):
    global compared
    compared += 1
    if expected != found:
        errors.append(f"{where}\n  expected: {expected}\n  found:    {found}")


def table(page, header):
    """The cells of each row of the table that starts with this header."""
    body = page.read_text(encoding="utf-8").split(f"\n{header}\n")[1].split("\n\n")[0]
    return [[c.strip() for c in row.strip("|").split("|")] for row in body.splitlines()[1:]]


def quoted(text):
    return re.findall(r'"([^"]*)"', text)


def expand(template):
    """Every sentence that an intent template gives."""
    group = re.search(r"\(([^()\[\]]*)\)|\[([^()\[\]]*)\]", template)
    if not group:
        return {" ".join(template.split())}
    options = group[1].split("|") if group[1] is not None else group[2].split("|") + [""]
    return set().union(*(expand(template[:group.start()] + o + template[group.end():])
                         for o in options))


def templates(lang, intent):
    lines = (LOCALE / lang / intent).read_text(encoding="utf-8").splitlines()
    return set().union(*(expand(line) for line in lines if line.strip()))


def matches(sentence, lang, intent, delayed=False):
    for template in templates(lang, intent):
        if delayed and "{delay}" not in template:
            continue
        pattern = re.escape(template).replace(re.escape("{delay}"), r"\d+(?:\.\d+)?")
        if re.fullmatch(pattern, sentence, re.IGNORECASE):
            return True
    return False


source = (ROOT / "__init__.py").read_text(encoding="utf-8")
skill = next(n for n in ast.parse(source).body if isinstance(n, ast.ClassDef))
methods = {f.name: f for f in skill.body if isinstance(f, ast.FunctionDef)}
handlers = {d.args[0].value: f for f in methods.values() for d in f.decorator_list
            if isinstance(d, ast.Call) and getattr(d.func, "id", "") == "intent_handler"}


def dialogs(method, seen):
    """Dialog names that a method can speak, through the methods it refers to."""
    seen.add(method.name)
    found = set()
    for node in ast.walk(method):
        if isinstance(node, ast.Call) and getattr(node.func, "attr", "") == "speak_dialog":
            found.add(node.args[0].value)
        if isinstance(node, ast.Attribute) and node.attr in methods and node.attr not in seen:
            found |= dialogs(methods[node.attr], seen)
    return found


def answers(intent, sentence):
    """Every line that the handler of an intent can speak for this sentence."""
    number = re.search(r"\d+", sentence)
    lines = set()
    for name in dialogs(handlers[intent], set()):
        for line in (LOCALE / "en-US" / f"{name}.dialog").read_text(encoding="utf-8").splitlines():
            line = line.replace("{path}", "*folder*")
            if number:
                line = line.replace("{delay}", number[0])
            lines.add(line.strip())
    return lines


# intents
intents = sorted(p.name for p in (LOCALE / "en-US").glob("*.intent"))
check("intent files and handlers", intents, sorted(handlers))
rows = table(COMMANDS, "| Intent | You say | Result | It answers |")
check("voice-commands.md: intents", intents, sorted({r[0].strip("`") for r in rows}))
rows = [(r[0].strip("`"), quoted(r[1])[0], r[2], r[3]) for r in rows]
for sentence, result, answer in table(README, "| You say | Result | It answers |"):
    sentence = quoted(sentence)[0]
    intent = next((i for i in intents if matches(sentence, "en-US", i)), None)
    rows.append((intent, sentence, result, answer))
for intent, sentence, result, answer in rows:
    check(f"{sentence!r} matches {intent}", True, bool(intent) and matches(sentence, "en-US", intent))
    if not intent:
        continue
    for line in quoted(answer):
        check(f"{sentence!r}: answer {line!r}", True, line in answers(intent, sentence))
    number = re.search(r"\d+", sentence)
    check(f"{sentence!r}: wait", f"waits {number[0]} seconds" if number else None,
          (re.search(r"waits \d+ seconds", result) or [None])[0])

# sentences in other languages in the README
for sentence, lang in re.findall(r'"([^"]+)" \(([a-z]{2}-[A-Z]{2})\)', README.read_text(encoding="utf-8")):
    check(f"README: {sentence!r} ({lang})", True, matches(sentence, lang, "take_screenshot.intent"))

failed = re.search(r'the skill says "([^"]+)" or "([^"]+)"', README.read_text(encoding="utf-8"))
check("README: failure answers",
      sorted((LOCALE / "en-US/screenshot_failed.dialog").read_text(encoding="utf-8").split("\n")[:2]),
      sorted(failed.groups()) if failed else None)

# language table
locales = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
rows = table(COMMANDS, "| Language | Take a screenshot | Ask for the folder | With a delay |")
order = LEADERS + [name for name in locales if name not in LEADERS]
check("voice-commands.md: languages in order", order, [r[0] for r in rows])
for lang, take, where, delay in rows:
    if lang not in locales:
        check(f"{lang}: no locale folder", [UNSUPPORTED] * 3, [take, where, delay])
        continue
    for cell, intent in ((take, "take_screenshot.intent"), (where, "screenshot_location.intent")):
        check(f"{lang}: {cell}", True, bool(quoted(cell)) and matches(quoted(cell)[0], lang, intent))
    if any("{delay}" in t for t in templates(lang, "take_screenshot.intent")):
        check(f"{lang} delay: {delay}", True, bool(quoted(delay)) and
              matches(quoted(delay)[0], lang, "take_screenshot.intent", delayed=True))
    else:
        check(f"{lang} delay", UNSUPPORTED, delay)

# setting, install line, gui.extension value, JSON blocks
key, default = re.search(r'settings\.get\("(\w+)"\) or "([^"]+)"', source).groups()
check("README.md: settings", [[f"`{key}`", f"`{default}`"]],
      [r[:2] for r in table(README, "| Key | Default | Effect |")])
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
check("README.md: install line", True,
      f"uv pip install --prerelease=allow {project['name']}\n" in README.read_text(encoding="utf-8"))
extension = re.search(r'get\("extension", ""\) == "([^"]+)"', source)[1]
rows = table(CAPTURE, "| Value of `gui.extension` | Who makes the image |")
check("capture.md: gui.extension value", f"`{extension}`", rows[0][0])
blocks = [json.loads(b) for page in PAGES
          for b in re.findall(r"```json\n(.*?)```", page.read_text(encoding="utf-8"), re.S)]
check("capture.md: JSON blocks", [{"gui": {"extension": extension}}, [key]],
      [blocks[0], list(blocks[1])])

# bus messages
topics = set(re.findall(r'"(ovos\.[a-z_]+(?:\.[a-z_]+)+)"', source))
if "show_notification" in source:
    topics.add("ovos.notification.api.set")  # the topic that the GUI interface sends
check("capture.md: bus messages", sorted(topics), sorted(
    r[0].strip("`") for r in table(CAPTURE, "| Message | The skill | Data | When |")))
sent = re.search(r'"ovos\.display\.screenshot\.get",\s*\{"(\w+)"', source)[1]
reply = re.search(r'data\.get\("(\w+)"\)',
                  ast.get_source_segment(source, methods["handle_screenshot_taken"]))[1]
rows = table(CAPTURE, "| Message | The skill | Data | When |")
check("capture.md: bus data", [f"`{sent}`", f"`{reply}`"], [r[2].split(",")[0] for r in rows[:2]])

print(f"compared {compared} items from {len(PAGES)} pages, {len(errors)} differences")
for error in errors:
    print(error)
sys.exit(1 if errors else 0)
