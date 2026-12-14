# GitHub and Team Contribution Workflow

The uploaded archive did not include a `.git` history, so prior commits and individual contributions cannot be verified from this package. Do not create fake or backdated commits. After creating a GitHub repository, each teammate should configure their own Git identity and commit the work they actually perform.

## First push (one teammate creates the repository)

```bash
git init
git add .
git commit -m "Initial StudentSuccess project"
git branch -M main
git remote add origin https://github.com/USERNAME/REPOSITORY.git
git push -u origin main
```

## Team contribution

Each teammate should clone the repository, create a branch, make a meaningful change, and push it under their own Git identity:

```bash
git checkout -b docs/user-guide
git add docs/USER_GUIDE.md
git commit -m "Add student user guide"
git push -u origin docs/user-guide
```

Open a Pull Request and merge after review. Replace the sample branch and file with the actual task. Never share passwords or personal access tokens in source files or chat.

## Repository hygiene

- Keep `.venv/`, `venv/`, `.env`, and `__pycache__/` out of Git.
- Keep `student_model.pkl` if the repository needs a ready-to-run demo model; check repository size limits first.
- Keep the UCI dataset attribution in the README and data documentation.
- Add actual screenshots from a running app to `docs/screenshots/` before the final submission.
