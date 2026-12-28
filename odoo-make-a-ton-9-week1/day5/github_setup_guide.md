# Day 5 – GitHub Setup Guide

Follow this guide to publish your `odoo-make-a-ton-9-week1` project to GitHub.

---

## 1. Create a GitHub Repository

1. Sign in to [https://github.com](https://github.com).
2. Click the **+** icon in the top-right corner and select **New repository**.
3. Set **Repository name** to: `odoo-make-a-ton-9-week1`
4. Choose **Public** (or **Private** if required by your mentor).
5. **Do not** initialize with a README, `.gitignore`, or license (this project already has them).
6. Click **Create repository** and copy the repository HTTPS URL (e.g. `https://github.com/<username>/odoo-make-a-ton-9-week1.git`).

---

## 2. Check Before Initializing Git

Open a terminal inside `odoo-make-a-ton-9-week1/` and check if Git is already initialized:

```bash
git status
```

- If it says `not a git repository`, proceed to Step 3.
- If it already shows a branch and tracked files, **do not** run `git init` again.
- Also check existing remotes with `git remote -v` before adding `origin` so you do not add duplicate remotes.

---

## 3. Initialize, Commit, and Push

Run these commands one by one from inside `odoo-make-a-ton-9-week1/`:

```bash
git init
git status
git add .
git commit -m "Initial commit: Odoo Make-A-Ton Week 1"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

### Command Explanations

- `git init`: Initializes a new local Git repository in the current folder.
- `git status`: Shows untracked, modified, and staged files so you can verify what will be committed (ensure no passwords, API keys, or `.env` files are listed).
- `git add .`: Stages all project files (respecting `.gitignore`) for the next commit.
- `git commit -m "..."`: Saves a snapshot of the staged files in local Git history with a descriptive message.
- `git branch -M main`: Renames the default branch to `main`.
- `git remote add origin YOUR_GITHUB_REPOSITORY_URL`: Connects your local repository to your remote GitHub repository under the name `origin`.
- `git push -u origin main`: Uploads your `main` branch commits to GitHub and sets `origin/main` as the default upstream branch.

---

## 4. Verify Uploaded Files

1. Refresh your GitHub repository page in the browser.
2. Confirm `README.md`, `.gitignore`, `learning-log.md`, `day1/` through `day5/`, and `evidence/` are visible.
3. Confirm no sensitive credentials or unwanted cache files (`__pycache__/`) were uploaded.

---

## 5. Updating the Repository After Completing Activities

After you complete the Day 1 assessments, Day 2 verification, Day 3–4 runs, screenshots, and the final report, push your updates:

```bash
git status
git add .
git commit -m "Complete Week 1 activities"
git push
```

> **Important:** Only mark the push as complete after you see `git push` succeed in the terminal and confirm your latest commit on GitHub.
