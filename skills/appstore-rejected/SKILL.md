---
name: appstore-rejected
description: "Work out what to do after Apple's App Review rejected or removed an app, or asked for information: what the message says, what is only a guess, whether to fix, answer, explain, defer, or appeal, and a draft reply with checked quotes. Use for \"Apple rejected my app\", \"guideline 4.3 spam rejection\", \"reply to App Review\", \"write an appeal to the App Review Board\", \"my app was removed from the App Store\", \"App 被拒了怎么办\", \"苹果审核被拒\", \"帮我写申诉\". Not for replying to customer reviews, Google Play, or a check before submitting (appstore-check)."
---

# App Store Rejected

Read `references/ground-rules.md` and `references/app-review.md`. Save the
current guidelines first if there are none.

1. **Get Apple's message word for word**, with every guideline in it, and whether
   the app was approved before. Screenshots or a retold message are not enough
   for quoting; say so and go on with what there is.
2. **Save it:** `submission-add --app "..." --version ...` (with `--update` if
   approved before), then
   `reviewbook.py message-add S1 <file> --kind rejection|information|removal`.
   A request for information is `information`, even under a guideline number. The
   answer gives the guidelines' text, a bug fix offer, earlier messages about the
   same guideline, and whether an appeal is possible now. The tool knows only
   what was recorded: if the user already replied or appealed, go by that. Do not
   save a message that is only retold; go on without the record.
3. **Say what it means,** for each guideline:
   - Apple's words, quoted
   - the part of the guideline it points to, quoted
   - what in the app fits that, from the project or the user
   - what stays a guess. When Apple does not say what is wrong, a question to App
     Review is better than a guess sent as a fix.
4. **Choose one route per message:** `fix`, `answer`, `explain`, `defer`, or
   `appeal`, with the reason. Follow the table in `references/app-review.md`.
   - If the message is right, say so. A good argument does not help an app that
     breaks the guideline.
   - Disagreeing starts with `explain`, a reply. It becomes `appeal` only when
     that reply did not settle it.
   - With a bug fix offer on an update that people need now, `defer` comes first.
   - Several guidelines with different answers: one route for the whole message,
     and an answer to each point.
5. **Draft** what they send. Short and polite: which guideline, what changed or
   how the app meets it, where to see it in the app, and one question if
   something is unclear. No thanks beyond a word, no pressure, no business
   troubles. Facts the user has not given stay as `[gaps]`.
6. **Check the draft:** `reviewbook.py draft-check <file> --message M1`. Fix
   guidelines not answered, passwords, and quotes that were not found, unless they
   quote the app itself, such as a button.
7. After they send it, offer to record it:
   `reviewbook.py reply-add M1 <file> --kind fix`.

If the same guideline came back, say what was tried before and do not propose it
again unchanged.
