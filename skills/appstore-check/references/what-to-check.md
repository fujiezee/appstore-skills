# What to check before submitting

Guideline numbers as of 2026-12-30. Read each one with `rule` before you use it.

## In the project

| Look for | Guideline |
|---|---|
| Purpose strings (`NS...UsageDescription`, also `INFOPLIST_KEY_NS...` in the project file) that are missing, or only name the resource | 5.1.1(ii) |
| Permissions the app asks for but does not use | 5.1.1(iii) |
| Creating an account without a way to delete it in the app | 5.1.1(v) |
| A login wall before features that need no account | 5.1.1(v) |
| Login through another company's account only | 4.8 |
| No link to the privacy policy inside the app | 5.1.1(i) |
| Personal data sent to a third party, including an AI service, without asking first | 5.1.2(i) |
| Digital goods or features sold without in-app purchase | 3.1.1 |
| A subscription screen without price, period, or what is included | 3.1.2(c) |
| User content without a filter, a way to report, a way to block, or contact details | 1.2 |
| Placeholder text, test data, dead links | 2.1(a) |
| Hidden switches, or undocumented features | 2.5.19 |
| Downloaded code that changes what the app does | 2.5.2 |
| A web page in a frame and little else | 4.2 |
| Another product's name or icon in the app's name or icon | 4.1(c) |

Many projects need none of these rows. Report only what this app has.

## Only a person or App Store Connect can tell

- the app on a real device with the current system, without crashes (2.1(a))
- a demo account that works during review, and the server switched on (2.1(a))
- in-app purchases that are complete and visible to the reviewer (2.1(b))
- screenshots that show the app in use (2.3.3)
- privacy answers that match what the app and its libraries collect (5.1.1, 5.1.2)
- review notes that describe new features (2.3.1(a)) and anything not obvious
- whether the app is different enough from what exists (4.3(b))
