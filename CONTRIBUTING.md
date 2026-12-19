# Contributing to EduPulse AI

A useful first contribution can be a corrected explanation, a reproducible bug report or a small improvement to keyboard or phone navigation.

## Report a problem

Open a [GitHub issue](https://github.com/GaneshshrishailTuppad/edupulse-ai/issues). Include the browser, screen size, whether you opened a file or a hosted site, steps to reproduce, expected result and actual result. Use the demo workspace to reproduce the problem. Keep real names, personal notes, grades and backup files out of public issues.

## Make a change

1. Create a branch for one change and open index.html locally.
2. Keep the app usable as a standalone HTML file. The CSS, interface, course material, storage validation and event handlers live in index.html. Keep the original prototype file as a redirect.
3. Put new learning material in the courses array. Each question has a prompt, four distinct choices, a zero-based answer index and a short explanation. Check facts and use original or appropriately licensed material.
4. Escape user-supplied values in HTML templates. Validate imported records and keep backup and study-pack formats separate. Include a migration path for changes that affect saved work.
5. Test with sample data, a blank workspace, keyboard navigation and a phone-width viewport. Add a regression check for bug fixes.
6. Open a pull request describing the change, how you verified it and any known limitations. For interface changes, include a screenshot with sample data only.

## Automated browser checks

The app has no runtime packages. The optional test uses Python 3.10 or later and Playwright. Run from the repository root in a virtual environment.

```sh
python -m pip install playwright
python -m playwright install chromium
python test_edupulse.py
```

Set CHROMIUM_PATH to a local Chromium executable to use it instead of the Playwright browser download. The test opens a temporary browser profile and writes downloads to a temporary folder. It uses no production account.

The suite checks the original link, date calculations, quiz scores, local persistence, assignments, attendance, logged time, notes, summaries, revision cards, custom questions, study packs, backups, theme selection and navigation from 320 to 1440 pixels.

## Before publishing

Open the hosted page and check one downloaded note and one backup restore in a clean browser profile. Confirm that the old HTML link still reaches the dashboard. Update the overview screenshot when the main layout changes.
