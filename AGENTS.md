# AGENTS.md

Instructions for AI agents working in this repo. Keep this file under 200 lines.

## Project profile

The owner fills this in. Keep one answer per line. `?` means not answered yet.

- **Name:** Coritero IAR Guitarra
- **Goal, in one sentence:** Keep the songs of Iglesia Adventista el Roble, with guitar chords, in one place that is easy to browse
- **Status:** setup (setup / active / paused / finished)
- **Visibility:** public (private / public)
- **Type:** personal (personal / job)
- **Kind:** music (code / documents / course / music / other)
- **Collaborators:** none (none / names, and what each one can see or do)
- **Sensitive data:** none (none / IDs / finances / students / clients / other)
- **Content language:** Spanish (English / Spanish / both)
- **Review pendings:** only when asked (weekly / monthly / only when asked)

### What can the agent do without asking?

Answer `yes` or `ask`. `?` counts as `ask`.

- **Edit files for a task I requested:** yes
- **Start tasks listed in "Agent can do now":** yes
- **Fix items in `issues.md`:** ask
- **Commit:** ask
- **Push:** ask

Always ask before deleting files the owner made, rewriting git history, changing who can see the repo, spending money, or sending a message to someone.

## Setup

Do this only while the profile has `?`. If this folder is the template itself (named `template`), do not run the setup: improve the template instead.

1. Read `inputs/idea.md`, if it exists, and look at the files already in the repo.
2. Fill in what is clear from them. Ask the owner for the rest in one short list, with a suggested answer for each. Never guess visibility, collaborators, sensitive data or permissions.
3. Replace `README.md` with one for this project: what it is, how to use it, and where things are.
4. Fill in "About this project" below with only what an agent needs and cannot see from the files.
5. Add the first tasks to `pendings.md` and the first improvements to `issues.md`.
6. Extend `.gitignore` for this kind of project.
7. Show the owner the result. When they approve it, set the status to `active` and delete this Setup section.

## Workflow

**At the start of a session**

1. Read `pendings.md`. Read `issues.md` when the work is about improving the repo.
2. If the owner asked for something specific, do that first, and mention only pendings that are urgent or overdue.
3. Otherwise, give a short summary: what waits on the owner, what the agent can do, and dates that have arrived. Then propose one next step.

**At the end of a task**

1. Check that the result works. If something could not be checked, say so.
2. Update `pendings.md`, `issues.md` and `README.md` if the work changed them.
3. Commit or push only as the profile allows.

## Pendings and issues

| File          | Use it for                                                      | Example                       |
| ------------- | --------------------------------------------------------------- | ----------------------------- |
| `pendings.md` | Tasks, decisions, answers and dates                             | "Renew the contract in April" |
| `issues.md`   | Bugs and improvements to the repo, its code or its documents    | "The search page is broken"   |

- Each item goes in only one file. Do not create other task lists.
- One action per item. Dates are `YYYY-MM-DD`.
- A note under an item is the owner's answer: follow it.
- Under "Agent needs your OK", only the owner ticks the box. `[x]` means go ahead.
- If an issue needs a decision from the owner, add the question to `pendings.md` with a link to the issue.
- Look at the real files before adding an item, and do not add duplicates.
- Finished items go to "Done" with the date. Keep the last 10.

## Rules

- **README:** in English, unless the owner says otherwise. Other content follows the profile.
- **Secrets:** never write passwords, keys or codes in any file. If you find one, tell the owner: deleting it does not remove it from git history.
- **Private data:** do not copy it into new files or send it to outside services.
- **Public repo:** before each commit, check the changes for personal data and secrets.
- **Job project:** do not add client, company or student data.
- **Collaborators:** they can read everything in the repo, including `pendings.md` and old commits. Write with that in mind.
- **`inputs/`:** raw files to process. Git ignores them. Do not delete them.
- **Facts:** do not guess missing information. Say what is missing.

## About this project

- `files_coritos/` holds the songs and nothing else: every file there goes in the menu. Songs are OpenSong XML.
- In `<lyrics>`, lines that start with `.` are chords, lines that start with a space are lyrics, and `[V1]`, `[C]` mark the sections. Chords line up with the lyrics below by column: do not reformat the spaces.
- `000_menu.md` is generated. Never edit it by hand: change the song or `.github/scripts/update_menu.py`, then run `python .github/scripts/update_menu.py`.
- `.github/workflows/update-menu.yml` does the same on each push to `main` that changes a song, and commits the result. Pull before starting work.
- File names keep Spanish accents. The song file is correct when it disagrees with the menu.
