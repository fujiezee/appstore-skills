#!/usr/bin/env python3
"""One made-up app through two rejections, with made-up guidelines and a simulated clock.

  python3 examples/demo.py
"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared" / "scripts"))
import reviewbook  # noqa: E402

clock = dt.datetime(2026, 12, 1, 9, tzinfo=reviewbook.UTC)
reviewbook.now = lambda: clock
RULES = """1. Safety
2. Performance
2.1 App Completeness
(a) Apps should be finished. Include a demo account if the app has a login.
3. Business
4. Design
4.3 Spam
(b) Apps should offer something that similar apps do not.
5. Legal
5.1.1 Data
(v) Apps with accounts must let people delete the account in the app."""
FIRST = """Guideline 2.1(a) - Information Needed
We could not sign in with the demo account. Password: rain-42

Guideline 5.1.1(v) - Data Collection and Storage
The app supports account creation but has no option to delete the account."""
DRAFT = """Guideline 2.1(a): the demo account works again; it is in the App Review Information section.
The guideline says "Include a demo account for every app". Tested on [device]."""


def run(*args, stdin=""):
    out, sys.stdin = io.StringIO(), io.StringIO(stdin)
    with contextlib.redirect_stdout(out):
        if reviewbook.main([str(a) for a in args]):
            raise SystemExit("demo failed")
    return json.loads(out.getvalue())


with tempfile.TemporaryDirectory() as folder:
    os.environ["APPSTORE_SKILLS_HOME"] = folder
    sys.stdout.reconfigure(encoding="utf-8")
    print("SYNTHETIC APP, MESSAGES AND GUIDELINES\n")
    run("guidelines-save", "-", stdin=RULES)
    run("submission-add", "--app", "Tidy Notes", "--version", "1.0")
    m = run("message-add", "S1", "-", "--kind", "rejection", stdin=FIRST)
    print(f"Message M1   {', '.join(m['message']['guidelines'])}; {m['passwords_removed']} password removed")
    for r in m["rules"]:
        print(f"  {r['id']:9}  {r['text']}")
    print(f"  Appeal     not now: {m['appeal']['why_not'][0]}\n")
    d = run("draft-check", "-", "--message", "M1", stdin=DRAFT)
    print("Draft check")
    print(f"  Not Apple's words   {d['quotes_not_found'][0]}")
    print(f"  Not answered        {', '.join(d['not_answered'])}")
    print(f"  Still to fill in    {', '.join(d['gaps_to_fill'])}\n")
    run("reply-add", "M1", "-", "--kind", "fix", stdin="Fixed both points in build 2.")
    clock += dt.timedelta(days=3)
    run("submission-add", "--app", "Tidy Notes", "--version", "1.0", "--build", "2", "--after", "M1")
    run("result-add", "S1", "replaced")
    m = run("message-add", "S2", "-", "--kind", "rejection", stdin="Guideline 5.1.1(v)\nThe delete button only turns the account off.")
    print(f"Message M2   5.1.1(v) again, first seen in {', '.join(m['seen_before']['5.1.1(v)'])}")
    clock += dt.timedelta(days=2)
    run("submission-add", "--app", "Tidy Notes", "--version", "1.0", "--build", "3", "--after", "M2")
    run("result-add", "S3", "approved")
    app = run("history")["apps"]["Tidy Notes"]
    print(f"History      {len(app['submissions'])} submissions, came back: {', '.join(app['came_back'])}, last result: {app['submissions'][-1]['result']}")
