# Coritero IAR Guitarra

Songbook (*coritero*) with lyrics and guitar chords, in Spanish, for Iglesia Adventista el Roble (IAR).

**[Open the song menu → 000_menu.md](000_menu.md)**

## Files

| File             | What it is for                                              |
| ---------------- | ----------------------------------------------------------- |
| `000_menu.md`    | List of all songs, with links. Generated, do not edit       |
| `files_coritos/` | The songs, one file each, in [OpenSong](https://opensong.org/) XML format |
| `.github/`       | The GitHub Action and script that rebuild the menu          |
| `AGENTS.md`      | Project profile, permissions and rules for AI agents        |
| `pendings.md`    | Tasks, decisions and dates                                  |
| `issues.md`      | Bugs and improvements                                       |
| `inputs/`        | Raw files to process. Not saved in git                      |

## Add a song

1. Add the song file to `files_coritos/`. On GitHub, open that folder first, then use **Add file → Upload files**.
2. Commit to `main`. The action updates `000_menu.md` in a new commit, usually within a minute or so.
3. If you work on a local copy, run `git pull` afterwards to get the new menu.

The menu also updates when a song is changed, renamed or deleted. It takes the name from the file name, the hymnal number (for example `HAJ 113` or `NHA 428`) from the file name or the `<title>`, and the key from `<key>`.

To rebuild it by hand, with Python 3:

```
python .github/scripts/update_menu.py
```
