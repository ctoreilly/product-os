# Customer data incident runbook

What to do when customer data is caught on its way into the remote repo, or gets there. Each step is something to ask Claude to do. The rule being enforced is `System/definitions.md`.

## The guard check fails on a pull request

The check named "Customer-data guard" failed, so the PR cannot merge. Nothing has reached `main`.

1. Ask Claude to read the failed check's output and name the file and the reason.
2. Move the flagged material out of the repo into your local store (`$POS_DATA`), or anonymize it to a pattern: the account removed, no person named, no figure.
3. Ask Claude to commit the fix to the same branch and push. The check re-runs.
4. Merge with "Squash and merge", so the commit that carried the data never lands in `main`. Delete the branch afterwards, since its history still holds the data.

## Your local commit is refused

The pre-commit guard stopped the commit and printed the file and reason. Nothing left your laptop. Fix the file as in step 2 above and commit again.

If the refusal is wrong, such as a colleague's address flagged as external, fix the cause rather than bypassing the guard: add the domain to `company.internal_email_domains` in `pos.config.json`, or tune the threshold as `System/definitions.md` describes.

## Customer data reached `main`

Stop and message the repo owner before doing anything else. Do not try to fix it with a new commit: the data stays in history, and everyone with access to the repo can read it.

The owner handles the rest with Claude:

1. Remove the file from the working tree and record what was exposed and for how long.
2. Rewrite `main` to drop the data from history, either with `git filter-repo` or by replacing history with one fresh commit of the cleaned tree, and force-push with admin rights.
3. Ask everyone who pulled since the exposure to re-clone.
4. If the data included credentials or a customer's personal information, follow your company's security incident process.
