# ovos-skill-screenshot

OpenVoiceOS skill that takes a screenshot on a voice command. It saves a PNG with `mss`, or asks ovos-shell for one over the bus.

## Map

| Path | Content |
| :--- | :--- |
| `__init__.py` | the whole skill: `ScreenshotSkill`, two intent handlers and one bus handler |
| `locale/<lang>/` | `.intent` and `.dialog` files, and `skill.json` |
| `test/unittests/` | handler tests and delay tests, with padacioso for the slots |
| `test/end2end/` | routing and effect tests on ovoscope, golden and negative sentences |
| `docs/` | user pages, index in `docs/index.md`, and the script that checks them |
| `version.py` | written by the release workflow |

The repository root is the package `ovos_skill_screenshot` (`package-dir` in `pyproject.toml`). The entry point is `ovos-skill-screenshot.openvoiceos` in the group `opm.skill`.

## Setup and test

```bash
uv venv && uv pip install --python .venv/bin/python --prerelease=allow -e '.[test]'
.venv/bin/python -m pytest test/unittests   # .github/workflows/build-tests.yml
.venv/bin/python -m pytest test/end2end     # .github/workflows/ovoscope.yml
uvx ruff check .                            # .github/workflows/lint.yml
python3 docs/check_examples.py              # pages against the source, standard library only
```

The build and ovoscope workflows install the system packages `swig` and `libfann-dev`. The ovoscope workflow also requires padatious.

## Rules

- Open pull requests against `dev`. Never edit `version.py`.
- `locale/en-US/` must exist (`skill-check.yml`).
- Each locale has every `.intent` file of `en-US`, and a `golden_utterances_<lang>.jsonl` file (`test/end2end/test_golden_utterances.py`).
- A golden sentence routes to its intent, and a negative sentence reaches no intent of this skill (same file). `ovoscope_min_routing_rate` in `pyproject.toml` sets the minimum routing rate.

Other checks:

- "take a picture" must not match an intent of this skill (`test/unittests/test_skill_methods.py`).
- After a change of a page, a locale file or `__init__.py`, run `python3 docs/check_examples.py`.
