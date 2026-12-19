# EduPulse AI

A study planner for students who want to manage deadlines, turn notes into revision cards and practise for exams in one browser. Teachers can prepare notes and multiple-choice questions for students to import on their own devices.

**[Download the standalone app](https://raw.githubusercontent.com/GaneshshrishailTuppad/edupulse-ai/main/index.html)** · [Report a problem](https://github.com/GaneshshrishailTuppad/edupulse-ai/issues) · [Contribute](CONTRIBUTING.md)

![EduPulse AI desktop dashboard with sample assignments, a weekly schedule, attendance and quiz progress](overview.png)

*The screenshot shows example records in the demo workspace.*

## Start in a minute

1. Save the raw [index.html](index.html) file and open it in a modern browser. If you see HTML source in a browser tab, use **Save page as** and keep the .html extension.
2. Explore the demo. For a personal planner, go to **Settings → Start fresh** and confirm. This clears demo entries and any edits you made to them. Built-in notes and quizzes remain.
3. Choose **Edit profile** to enter your display name, course and weekly study goal.
4. Add a deadline in **Assignments**. Select its title to change or delete it. Tick the box to complete it and reopen it from the Completed filter.

The app runs from one HTML file without a build, login, API key, external fonts or network requests. For predictable browser storage, serve the folder locally or use GitHub Pages. Local file storage behaviour varies by browser.

## Try a revision session

Open **Revision cards**, paste the following lines and choose **Make cards**.

```text
Stack: The last item added is the first removed.
Queue: The first item added is the first removed.
Array: Access by index takes constant time.
```

Flip each card to reveal its answer. To keep the source, save it as a new note in **Subjects & notes**. Choose **Practice quiz → Data Structures** to test recall, read explanations and retry missed questions.

The built-in library has 8 notes and 24 questions spanning Data Structures, Database Management, Web Technologies, Discrete Math, Operating Systems, C Programming, Statistics and Digital Electronics.

### How the revision tools work

- **Study cards** split each line at a term separator such as a colon. For a plain line of at least three words, the tool hides its ending. Use one concept per line for predictable results.
- **Quick summary** ranks sentences by word frequency and length, then displays up to three excerpts in source order. It cannot answer questions or verify the source material.
- **Read note** lets you download text, print or use your browser’s Save as PDF option.

EduPulse AI is the project name. This version uses local text processing and includes no generative AI service.

## Share a lesson with a class

1. Switch to **Teacher** and add a question with four choices, the correct answer and an explanation. Add class notes if needed.
2. Choose **Create study pack**, select the items and download the JSON file. Review the contents before sharing the file yourself.
3. Students choose **Subjects & notes → Import pack**, select the file and confirm. Notes appear in the library and questions join their subject's quiz pool. Identical items are skipped.

Packs include answers, so use them for practice. The teacher and student switches change the tools available in the same workspace. There are no remote classrooms, sign-ins, permission boundaries or online submissions.

## Understand the dashboard

| Measure | Calculation |
| --- | --- |
| Attendance | Total classes attended divided by all classes held. Edit the cumulative totals for each subject under Progress. |
| Assignments | Open assignments count until marked complete. The ring measures the completed share of all tasks. |
| Quiz average | Correct answers divided by all questions in finished attempts, including retries. Each attempt counts when its last answer is checked. |
| Weekly study | Logged minutes since Monday in local time, compared with your weekly target. Timetable entries repeat weekly and count only after you log time. |

## Data and backups

All saved planner records use browser local storage. In-progress quizzes, generated cards and unsaved text are temporary. A new device, browser profile, origin or file location may show a different workspace. Anyone with access to the same browser profile can read the data. Avoid storing sensitive student information.

Use **Settings → Export backup** before moving or clearing data. **Import backup** replaces the workspace after confirmation. Backups are unencrypted JSON and contain personal records. Share a study pack instead. The import limit is 10 MB, and available browser storage may be smaller. A warning appears if changes cannot be stored. Export a backup before leaving that tab.

## Run from source

Clone or extract this repository. In the project folder, run the following command with Python 3.

```sh
python -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://127.0.0.1:8000). The original file name, [prototypeforstudentinovation.html](prototypeforstudentinovation.html), redirects to the app so old links keep working.

For [GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site), publish the repository root from the main branch. The browser tests and contribution guidelines are in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

See the repository's LICENSE file for licensing terms.
