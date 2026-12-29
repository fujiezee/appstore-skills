---
name: appstore-history
description: "Keep and read a record of an app's App Store submissions: each App Review message, what was replied, how it ended, which guidelines came back, and what Apple changed in its guidelines since. Use for \"which App Review rejections have I had\", \"record this rejection\", \"my app was approved, save that\", \"what changed in the App Store guidelines\", \"我的 App 被拒过几次\", \"记录这次审核结果\", \"苹果审核指南有什么变化\". Not for deciding how to answer a rejection (appstore-rejected), sales or download numbers, or customer reviews."
---

# App Store History

Read `references/ground-rules.md`.

**Record** only what happened, with the date if it was not today (`--at`):

- `reviewbook.py submission-add --app "..." --version 1.2 --build 34`, with
  `--update` if the app was approved before, and `--after M1` if this build
  answers a message
- `reviewbook.py message-add S1 <file> --kind rejection|information|removal`, with
  Apple's words unchanged
- `reviewbook.py reply-add M1 <file> --kind fix|explain|answer|defer|appeal`
- `reviewbook.py result-add S1 approved|withdrawn|replaced`

Entries cannot be edited. If a message is only retold, keep it out of the record
and ask for the original.

**Read** with `reviewbook.py history --app "..."`:

1. Start with what is open, then guidelines under `came_back`, then the rest.
2. For a guideline that came back, compare the messages and what was tried. Use
   `reviewbook.py message M1` for the words.
3. `deferred` issues must be fixed in the next update; Apple does not defer them
   twice.
4. An approval after a reply does not prove that the reply was the reason. With a
   few cases, tell what happened and draw no rule.

**What changed in the guidelines:** save the page again with
`reviewbook.py guidelines-save <file>`. It lists what was changed, added, and
gone since the last copy. Read each with `reviewbook.py rule`, and say which ones
concern this app. With only one saved copy, there is nothing to compare; say so.
