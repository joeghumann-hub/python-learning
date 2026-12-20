# Git basics

One running file for everything Git. New Git tips get added here as they come up.

The everyday loop for saving work to GitHub:

```bash
git status                      # what changed?
git add week-01/my_file.py      # stage a file (needed for new AND changed files)
git commit -m "Add my_file"     # save a snapshot with a message
git push                        # send commits to GitHub
```

## Things I learned

- `git --version` (two dashes), not `git -version`.
- `-m` gives the commit message. `-h` shows help (that's what printed the big wall of text).
- A new file must be `git add`-ed before Git will commit it.
- On Ubuntu, run Python with `python3`, not `python`.

## Good commit messages

- Short, imperative, says what the commit does: `Add server info exercise`.
- Skip prefixes like "Update:" and file names. Git already records which files changed.

## Editor tip

In VS Code, turn on **Files: Insert Final Newline** so files always end with a newline
(GitHub warns "No newline at end of file" otherwise).
