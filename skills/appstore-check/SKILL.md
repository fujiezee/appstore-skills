---
name: appstore-check
description: "Check an iOS, iPadOS, or Mac app against Apple's current App Review Guidelines before it is submitted to the App Store: problems with the guideline's exact words and the place in the project, and what only the user can check. Use for \"check my app before I submit it\", \"will Apple reject this\", \"is my app ready for App Review\", \"does this break an App Store guideline\", \"提交 App Store 前帮我检查\", \"这个会被苹果拒吗\", \"上架前自查\". Not for a rejection that already came (appstore-rejected), Google Play, building or uploading the app, or App Store search ranking."
---

# App Store Check

Read `references/ground-rules.md` and `references/what-to-check.md`. Save the
current guidelines first if there are none.

1. **Know the app.** What it does, for whom, whether it has accounts, payments,
   user content, or AI services, and whether it is new or an update. Take this
   from the project; ask at most three questions about the rest.
2. **Look.** Go through the first table and read the files that matter. An empty
   search is not proof: a library or the server may do it.
3. **Read the guideline** with `reviewbook.py rule <number>` for every point you
   report. If its words do not cover the case, drop the point.
4. **Earlier rejections.** Run `reviewbook.py history --app "<name>"` if the user
   keeps records. A guideline that came back is checked first.
5. **Answer:**
   - **Fix first:** breaks a guideline. Give its number, its exact words, the
     file and line, and the smallest change.
   - **Unclear:** depends on something you could not see. Say what would settle it.
   - **You must check:** the points from the second list that apply to this app.

   With nothing to fix, say "I found nothing in what I could read", and name what
   you read. Never say that it will pass.

A matter of taste, or good practice without a guideline, is not a finding. Do not
change the project unless asked.

For the review notes, use facts from the project and the user: what is new and
where to find it, what is not obvious, which outside services it uses, and
devices tested. Mark what is missing.

To keep a record after they submit:
`reviewbook.py submission-add --app "..." --version 1.2 --build 34`, with
`--update` if the app was approved before.
