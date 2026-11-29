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
| `.github/dependabot.yml` | Dependabot version updates for `uv.lock` (security updates are on in the repository settings) |
| `.github/workflows/depquiet.yml` | written by `depquiet init --github`: a weekly fix pull request, with `fix-pr-test: "mypy && pytest -x -q"` |

[depquiet](https://github.com/samuelrojas-dev/depquiet) runs that command on a copy of the
project without its plan and with it. When the plan breaks it, depquiet finds the fix that
does, leaves it out of the pull request with the failing output, and opens the pull request
with the rest.

## Results

Real runs, November 28, 2026.

`main` has the vulnerable lock again: a revert of pull request #2, so that Dependabot
security updates open their pull request on the same state depquiet started from.
depquiet's fixed lock is the one in #2.

**depquiet, [pull request #2](https://github.com/samuelrojas-dev/depquiet-green-pr-demo/pull/2):**
one pull request for the three advisories, checked with `mypy && pytest -x -q` on a copy
before it was opened. It found that urwid 4.0.7, the advisory's fix, breaks mypy, and took
4.2.5, the newest release `urwid<5` allows, which passes. Only `uv.lock` changes. CI: green.

| Package | From | To |
|---|---|---|
| idna | 3.11 | 3.15 |
| pygments | 2.19.2 | 2.20.0 |
| urwid | 3.0.3 | 4.2.5 (4.0.7 breaks mypy) |

**Dependabot version updates:** one pull request per package, each to the newest release:
[pygments 2.21.0](https://github.com/samuelrojas-dev/depquiet-green-pr-demo/pull/1),
[idna 3.20](https://github.com/samuelrojas-dev/depquiet-green-pr-demo/pull/3) and
[urwid 5.2.1](https://github.com/samuelrojas-dev/depquiet-green-pr-demo/pull/5), which widens
`urwid<5` to `<6`. CI: green on all three; urwid 5 does not break mypy here.

**Dependabot security updates:** GitHub's documentation says they move a dependency "to the
minimum version that includes the patch", which for urwid is 4.0.7. Turned on November 28;
this section gets the link and the CI result once that pull request exists.

**depquiet's first run**, before 0.65.0, left urwid out because 4.0.7 broke mypy: it did
not try a newer release. That is fixed; the pull request above is the second run.

urwid's advisory (CVE-2026-103022) is in `urwid/display/web.py`, which this app never
imports, so leaving urwid at 3.0.3 costs nothing here.
