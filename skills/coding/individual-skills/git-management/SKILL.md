---
name: git-management
description: Professional Git practices, atomic commit formulation, conventional commit standards, branch management, merge conflict resolution, clean diff hygiene, and safe stash/rebase workflows.
---

# Git Management Skill

## Purpose
Enforce disciplined, professional Git version control workflows. Ensures clean commit history, descriptive conventional commit messages, isolated branch strategies, safe rebasing, and prevention of accidental history loss or uncommitted changes clobbering.

## Activation Triggers
- Committing code, creating branches, rebasing, or formulating pull requests.
- User requests: "commit changes", "create git branch", "format conventional commit", "resolve merge conflict".
- Managing unstaged modifications or reviewing git log.

## Step-by-Step Procedure

1. **Working Tree Inspection & Diff Hygiene**:
   - Run `git status` to inspect modified, staged, and untracked files.
   - Run `git diff` to review all pending changes line-by-line.
   - Ensure no unintended files (temporary scratch files, `.env`, `.DS_Store`, build outputs) are tracked.
   - Verify that code formatting matches existing repository style without excessive whitespace churn.

2. **Atomic Change Staging**:
   - Stage changes logically related to a single concern: `git add <specific-files>`.
   - Never run blind `git add .` if unrelated edits exist in the workspace.
   - Separate refactoring from functional changes into distinct commits.

3. **Conventional Commit Message Formulation**:
   - Format: `<type>(<scope>): <short description>` followed by optional body and breaking change notes.
   - Standard Types:
     - `feat`: A new user-facing feature.
     - `fix`: A bug fix.
     - `refactor`: Code change that neither fixes a bug nor adds a feature.
     - `test`: Adding missing tests or correcting existing tests.
     - `docs`: Documentation only changes.
     - `perf`: A code change that improves performance.
     - `chore`: Maintenance tasks, dependency updates, build tooling.
   - Guidelines:
     - Use imperative, present tense ("add feature" not "added feature").
     - Do not capitalize the first letter of the subject line.
     - Do not end the subject line with a period.
     - Explain *what* and *why*, not just *how*.

4. **Branch & PR Lifecycle Management**:
   - Use descriptive branch names: `feat/<feature-name>`, `fix/<bug-name>`, `refactor/<target>`.
   - Keep feature branches synchronized with base branch using rebase (`git fetch origin && git rebase origin/main`) to maintain linear history.
   - Before pushing, verify all local commits compile and pass tests.

5. **Safe Merge Conflict Resolution**:
   - Understand both incoming and current changes before resolving conflicts.
   - Keep only the intentional merged logic.
   - After resolution, run the full test suite and build before finalizing the merge or rebase.

6. **Safety Gates for Destructive Commands**:
   - Never run `git reset --hard`, `git clean -fd`, or `git push --force` without explicit confirmation.
   - Use `git stash push -m "description"` to safely store experimental work without losing edits.

## Required Checks
- [ ] `git status` verified before and after operations.
- [ ] Commit message conforms to Conventional Commits specification.
- [ ] No secrets or unwanted files included in the commit.
- [ ] Code builds and passes tests at the commit point.

## Expected Output
- Staged atomic commits with high-quality conventional messages.
- Clean git history graph (`git log --oneline -n 5`).
- Uncluttered working tree.

## Common Failure Cases
- Vague commit messages ("updates", "fixed bug", "WIP", "stuff").
- Committing temporary `.env` files with API keys or tokens.
- Forcing pushes (`git push -f`) that clobber remote collaborators' work.

## Security Considerations
- Check `.gitignore` before tracking new files.
- If credentials were accidentally committed, do NOT merely delete them in a new commit: revoke the credential immediately and rewrite git history using `git-filter-repo` or BFG.
