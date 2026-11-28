# depquiet green PR demo

A small console app that uses urwid's `ListWalker` the way
[mitmproxy](https://github.com/mitmproxy/mitmproxy)'s flow list does, with three
dependencies locked at releases that have advisories: urwid 3.0.3, idna 3.11 and
pygments 2.19.2.

The fix for urwid's advisory is 4.0.7, and urwid 4 breaks mypy on code like this:

```
app.py:28: error: Cannot instantiate abstract class "Walker" with abstract attributes
"__getitem__", "next_position" and "prev_position"  [abstract]
```

It did the same to mitmproxy: a lock refresh that moved urwid to 4.0.7 failed mypy with 63
errors, the Windows tests and the standalone builds
([mitmproxy#8651](https://github.com/mitmproxy/mitmproxy/pull/8651)).

## What is here

| File | What it does |
|---|---|
| `app.py`, `tests/` | the app and its tests |
| `.github/workflows/ci.yml` | CI: `mypy` and `pytest` on every push and pull request |
| `.github/dependabot.yml` | Dependabot version updates for `uv.lock` |
| `.github/workflows/depquiet.yml` | written by `depquiet init --github`: a weekly fix pull request, with `fix-pr-test: "mypy && pytest -x -q"` |

[depquiet](https://github.com/samuelrojas-dev/depquiet) runs that command on a copy of the
project without its plan and with it. When the plan breaks it, depquiet finds the fix that
does, leaves it out of the pull request with the failing output, and opens the pull request
with the rest.

## Results

Filled in from the real runs once they happen.

urwid's advisory (CVE-2026-103022) is in `urwid/display/web.py`, which this app never
imports, so leaving urwid at 3.0.3 costs nothing here.
