import datetime as dt
import io
import json
import os
import re
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "shared" / "scripts"), str(ROOT / "tools")]
import reviewbook as b  # noqa: E402
import sync  # noqa: E402

T0 = dt.datetime(2026, 12, 1, 12, tzinfo=b.UTC)
DAY = dt.timedelta(days=1)
# Made-up rules in the shape of Apple's page: numbers alone on a line, lettered parts, letters joined to numbers.
PAGE = """<html><body><nav>4.3 Menu</nav><p>Introduction. 1 thing first.</p><ul>
<li><strong>1. Safety</strong> Be safe.</li>
<li><strong>2. Performance</strong><ul><li><strong>2.1 Complete</strong><ul>
<li><strong>(a)</strong> Send only finished apps, without placeholder text.</li><li><strong>(b)</strong> Show every purchase to the reviewer.</li></ul></li>
<li id="2.3.1"><strong>2.3.1</strong><ul><li><strong>(a)</strong> Describe new features in the notes.</li></ul></li></ul></li>
<li><strong>3. Business</strong><ul><li><strong>3.1.2 Subscriptions:</strong> Give value.</li><li><strong>3.1.2(a) Uses:</strong> At least seven&nbsp;days.</li></ul></li>
<li><strong>4. Design</strong><ul><li><strong>4.3 Spam</strong><ul><li><strong>(a)</strong> Do not send the same app twice.</li>
<li><strong>(b)</strong> Do not send apps that are just like others. Offer something better.</li></ul></li></ul></li>
<li><strong>5. Legal</strong><ul><li><strong>5.1.1 Data</strong><ul><li><strong>(i)</strong> Link the policy.</li><li><strong>(v)</strong> Offer account deletion.</li></ul></li></ul></li>
</ul><h2>After You Submit</h2><p>4.9 days</p><p>Last Updated: October 16, 2026</p></body></html>"""
SPAM = "Guideline 4.3(b) - Design - Spam\n\nYour app is similar to other apps. Please change the concept."


class Case(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home, self.clock = Path(tmp.name) / "data", T0
        for p in (mock.patch.dict(os.environ, {"APPSTORE_SKILLS_HOME": str(self.home)}),
                  mock.patch.object(b, "now", lambda: self.clock)):
            p.start()
            self.addCleanup(p.stop)

    def run_tool(self, *args, stdin="text", fails=None):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err), mock.patch("sys.stdin", io.StringIO(stdin)):
            code = b.main([str(a) for a in args])
        if fails:
            self.assertEqual(code, 2)
            self.assertIn(fails, err.getvalue())
            return None
        self.assertEqual(code, 0, err.getvalue())
        return json.loads(out.getvalue())

    def rules(self, page=PAGE):
        return self.run_tool("guidelines-save", "-", stdin=page)

    def submit(self, *extra, app="Tidy", version="1.0"):
        return self.run_tool("submission-add", "--app", app, "--version", version, *extra)["id"]

    def message(self, text=SPAM, kind="rejection", sub="S1"):
        return self.run_tool("message-add", sub, "-", "--kind", kind, stdin=text)

    def reply(self, kind, message="M1", text="Our app sorts by date."):
        return self.run_tool("reply-add", message, "-", "--kind", kind, stdin=text)


class Guidelines(Case):
    def rule(self, *ids):
        return self.run_tool("rule", *ids)["rules"]

    def test_every_form_of_number_is_found(self):
        self.assertEqual(self.rules()["guidelines"], 10)
        self.assertEqual([r["id"] for r in self.rule("Guideline 4.3 (B)", "4.0", "2.1.0", "2.3.1(a)", "3.1.2(a)", "5.1.1(v)")],
                         ["4.3(b)", "4", "2.1", "2.3.1(a)", "3.1.2(a)", "5.1.1(v)"])

    def test_text_is_exact_and_ends_at_the_next_part(self):
        self.rules()
        a, both, uses = self.rule("4.3(a)", "4.3", "3.1.2(a)")
        self.assertEqual(a["text"], "(a) Do not send the same app twice.")
        self.assertIn("Offer something better.", both["text"])
        self.assertIn("seven days", uses["text"])
        self.assertNotIn("4.9", b.current()["parts"])

    def test_unknown_numbers_give_no_text(self):
        self.rules()
        missing, near = self.rule("9.9", "4.3(z)")
        self.assertIsNone(missing["text"])
        self.assertEqual(near["id"], "4.3")
        self.assertIn("not a separate part", near["note"])
        self.run_tool("rule", "spam", fails="not a guideline number")

    def test_copied_text_works_too(self):
        self.assertEqual(self.rules(b.plain(PAGE))["guidelines"], 10)

    def test_other_pages_are_refused(self):
        self.run_tool("rule", "4.3", fails="no guidelines saved")
        self.run_tool("guidelines-save", "-", stdin="Security Verification", fails="does not look like")

    def test_old_copy_warns(self):
        self.rules()
        self.clock += 31 * DAY
        self.assertIn("31 days old", self.run_tool("rule", "4.3")["guidelines"]["warning"])

    def test_changes_between_copies(self):
        self.rules()
        self.clock += DAY
        r = self.rules(PAGE.replace("same app twice", "same app again").replace("<li><strong>(v)", "<li><strong>(iv)</strong> New.</li><li><strong>(v)"))
        self.assertEqual(r["changed"], ["4.3", "4.3(a)", "5.1.1"])
        self.assertEqual((r["added"], r["gone"]), (["5.1.1(iv)"], []))


class Drafts(Case):
    def setUp(self):
        super().setUp()
        self.rules()
        self.submit()
        self.message(SPAM + "\n\nGuideline 2.1(a) - Performance\n\nWe found a crash.")

    def check(self, text):
        return self.run_tool("draft-check", "-", "--message", "M1", stdin=text)

    def test_real_quotes_pass_and_changed_ones_are_reported(self):
        r = self.check('Guideline 4.3(b) says “Do not send apps that are just like others.” You wrote "Your app is similar ... change the concept". '
                       'Guideline 2.1 (a): "Send only finished and tested apps".')
        self.assertEqual(r["quotes_checked"], 3)
        self.assertEqual(r["quotes_not_found"], ["Send only finished and tested apps"])
        self.assertEqual((r["not_answered"], r["not_in_the_message"]), ([], []))

    def test_parts_of_a_quote_must_follow_each_other(self):
        self.assertEqual(len(self.check('"change the concept ... Your app is similar"')["quotes_not_found"]), 1)

    def test_missing_answers_gaps_and_unknown_numbers(self):
        r = self.check("Guideline 4.3(b): it differs, tested on [device]. See [the page](https://example.com). Guideline 8.8 too.")
        self.assertEqual(r["not_answered"], ["2.1(a)"])
        self.assertEqual(r["unknown_guidelines"], ["8.8"])
        self.assertEqual(r["gaps_to_fill"], ["[device]"])

    def test_password_is_reported(self):
        self.assertTrue(self.check("User demo, password: hunter2")["holds_a_password"])
        self.assertFalse(self.check("The password field now works.")["holds_a_password"])


class Process(Case):
    def setUp(self):
        super().setUp()
        self.rules()
        self.submit()

    def appeal(self, m="M1"):
        return self.run_tool("message", m)["appeal"]

    def test_reply_comes_before_an_appeal(self):
        self.message()
        self.assertIn("no reply is recorded", self.appeal()["why_not"][0])
        self.assertIn("no reply is recorded", self.reply("appeal")["warning"][0])

    def test_one_appeal(self):
        self.message()
        self.reply("explain")
        self.assertTrue(self.appeal()["possible_now"])
        self.assertNotIn("warning", self.reply("appeal"))
        self.assertIn("allows one", self.appeal()["why_not"][0])

    def test_reply_to_an_earlier_message_counts(self):
        self.message()
        self.reply("explain")
        self.message("We read your reply. " + SPAM)
        self.assertTrue(self.appeal("M2")["possible_now"])
        self.reply("appeal", "M2")
        self.assertIn("allows one", self.appeal("M1")["why_not"][0])
        self.submit(version="2.0")
        self.message(sub="S2")
        self.assertFalse(self.appeal("M3")["possible_now"])

    def test_no_appeal_after_a_changed_build(self):
        self.message()
        self.reply("explain")
        self.submit("--after", "M1", version="1.1")
        self.assertIn("S2", self.appeal()["why_not"][0])

    def test_information_request_is_answered(self):
        self.message("Guideline 2.1 - Information Needed", kind="information")
        self.assertIn("asks for information", self.appeal()["why_not"][0])

    def test_offer_is_used_once(self):
        offer = "Bug Fix Submissions: The issues we've identified below are eligible to be resolved on your next update.\n\n" + SPAM
        self.assertTrue(self.message(offer)["bug_fix_offer"])
        self.assertNotIn("warning", self.reply("defer"))
        self.submit(version="1.1")
        r = self.message(offer, sub="S2")
        self.assertEqual(r["cannot_defer_again"], ["4.3(b)"])
        self.assertEqual(r["seen_before"], {"4.3(b)": ["M1"]})
        self.assertIn("already deferred", self.reply("defer", "M2")["warning"][0])

    def test_no_offer(self):
        self.assertFalse(self.message()["bug_fix_offer"])
        self.assertIn("no bug fix offer", self.reply("defer")["warning"][0])

    def test_apps_are_kept_apart(self):
        self.message()
        self.submit(app="Other")
        self.assertEqual(self.message(sub="S2")["seen_before"], {})

    def test_message_without_a_number(self):
        r = self.message("Your app crashed at launch.")
        self.assertEqual(r["message"]["guidelines"], [])
        self.assertIn("names no guideline", r["note"])

    def test_works_without_saved_guidelines(self):
        for f in (self.home / "guidelines").glob("*"):
            f.unlink()
        self.assertIn("no guidelines saved", self.message()["warning"])


class Records(Case):
    def test_history_counts_what_came_back(self):
        self.rules()
        self.submit()
        self.message()
        self.reply("fix")
        self.submit("--after", "M1", version="1.1")
        self.message(sub="S2")
        self.run_tool("result-add", "S1", "replaced")
        app = self.run_tool("history", "--app", "tidy")["apps"]["Tidy"]
        self.assertEqual(app["came_back"], {"4.3(b)": ["M1", "M2"]})
        self.assertEqual([s["result"] for s in app["submissions"]], ["replaced", "open"])
        self.run_tool("history", "--app", "none", fails="nothing saved")

    def test_passwords_are_not_stored(self):
        self.submit()
        self.assertEqual(self.message("Demo password: hunter2 failed")["passwords_removed"], 1)
        self.assertEqual(self.reply("answer", text="密码：abc123")["passwords_removed"], 1)
        saved = (self.home / "ledger.jsonl").read_text(encoding="utf-8")
        self.assertNotIn("hunter2", saved)
        self.assertNotIn("abc123", saved)

    def test_changed_records_are_detected(self):
        self.submit()
        path = self.home / "ledger.jsonl"
        path.write_text(path.read_text(encoding="utf-8").replace("Tidy", "Tidu"), encoding="utf-8")
        self.run_tool("history", fails="was changed after")

    def test_wrong_ids_and_times(self):
        self.run_tool("message-add", "S9", "-", "--kind", "rejection", fails="no submission S9")
        self.run_tool("submission-add", "--app", "A", "--version", "1", "--at", "2027-01-01", fails="in the future")
        self.run_tool("submission-add", "--app", "A", "--version", "1", "--after", "M1", fails="no message M1")


class Repository(unittest.TestCase):
    def test_copies_match(self):
        for skill, files in sync.NEEDS.items():
            for rel in files:
                self.assertEqual((ROOT / "shared" / rel).read_bytes(), (ROOT / "skills" / skill / rel).read_bytes(), f"{skill}/{rel}")

    def test_skills_name_only_files_and_commands_that_exist(self):
        script = (ROOT / "shared/scripts/reviewbook.py").read_text(encoding="utf-8")
        commands = set(re.findall(r'add\("([a-z-]+)"', script))
        for skill in sync.NEEDS:
            folder = ROOT / "skills" / skill
            text = (folder / "SKILL.md").read_text(encoding="utf-8")
            self.assertIn(f"\nname: {skill}\n", text)
            self.assertLessEqual(len(re.search(r'^description: "(.*)"$', text, re.M)[1]), 1024, skill)
            for rel in re.findall(r"`((?:references|scripts)/[\w./-]+)`", text):
                self.assertTrue((folder / rel).exists(), f"{skill}: {rel}")
            self.assertLessEqual(set(re.findall(r"reviewbook\.py ([a-z-]+)", text)), commands, skill)

    def test_script_has_no_network_code(self):
        script = (ROOT / "shared/scripts/reviewbook.py").read_text(encoding="utf-8")
        self.assertNotRegex(script, r"import (urllib|http|socket|requests|subprocess)")

    def test_manifests_agree(self):
        load = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))
        claude, codex = load(".claude-plugin/plugin.json"), load(".codex-plugin/plugin.json")
        market = load(".claude-plugin/marketplace.json")["plugins"][0]
        self.assertEqual({claude["version"], codex["version"], market["version"]}, {"0.1.0"})
        self.assertEqual({claude["name"], codex["name"], market["name"], load(".agents/plugins/marketplace.json")["plugins"][0]["name"]}, {"appstore-skills"})


if __name__ == "__main__":
    unittest.main()
