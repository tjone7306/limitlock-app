# x-limitlock-backlog (Dec 15 2026)

Branch `ll/backlog-1215`. Not merged, not deployed. Merging to `main` publishes to GitHub Pages.

## Action needed

**The live privacy policy does not match the app.** It should be rewritten before the next
App Store submission. The wording was not changed here because that changes legal meaning.

| Policy says | App does (read from source; not device-tested) |
| --- | --- |
| No personal data is sent to external servers | Optional sign-in (email, Google, Apple). Signed-in tournament users send profile details and catch data to Google Firebase. |
| (silent) | Uses location; coordinates are sent to Google to find nearby lakes. |
| Speech recognition is on-device and audio is never sent to a server | On-device recognition is not forced, so iOS may send audio to Apple. |
| Data is held in memory and gone when the app closes | Bags, logbook, photos and settings are saved on the device. |
| (silent) | Uses the camera and photo library; offers an annual subscription through Apple. |
| (silent) | Gives no way to request deletion of an account or cloud data. |

The App Store privacy answers should be checked against the same list.

## Support page

| Claim | Status |
| --- | --- |
| Tap a fish to edit it | iPhone only. **Fixed** in the text. |
| Limit locks after the first fish | iPhone only; the Watch app still lets you change it. **Fixed** in the text. |
| Watch syncs with phone; log from either device | Sync carries weight, color tag and limit. Left as is. |

## Landed

1. Support FAQ: the two iPhone-only statements now say so.
2. `index.html` added (the site root had no page) and the two pages now link to each other.
3. `CLAUDE.md` now says what this repo really is (web pages, not the Xcode project).
4. `tests/test_pages.py`: 8 tests for structure, links, contact address and third-party loads.
   `python3 -B -m unittest discover -s tests`: 8 passed.

No TODO or FIXME markers exist in this repo.

## Not in this public file

This repo is public and the app source is private. Source references, app bugs found while
checking the pages, and a draft replacement policy are on the Mac mini in
`/Users/tim/dev/_cos_overnight_1214/x-limitlock-backlog-private/`.
