---
name: github-settings
description: Configure GitHub repository settings, branch rulesets, security, and Dependabot. Use when setting up or hardening a GitHub repo.
---

Configure a GitHub repository via `gh api` (ensure the active token has admin scope; unset `GITHUB_TOKEN` if a codespace token lacks admin rights).

## 1. Repository & Actions Settings

Apply via `PATCH /repos/{owner}/{repo}` and `PUT /repos/{owner}/{repo}/actions/permissions/workflow`:

- **Merge & branches:** `allow_merge_commit: false`, `allow_squash_merge: true`, `allow_rebase_merge: true`, `delete_branch_on_merge: true`, `allow_auto_merge: true`, `allow_update_branch: true`
- **Features:** `has_wiki: false`, `has_projects: false`, `has_issues: true`
- **Actions token:** `default_workflow_permissions: "read"`, `can_approve_pull_request_reviews: false`

## 2. Security & Dependabot

- Enable `vulnerability-alerts` (`PUT`) and `automated-security-fixes` (`PUT`).
- On **public** repos (or repos with Advanced Security), enable `secret_scanning` and `secret_scanning_push_protection` via `security_and_analysis`.
- Add `.github/dependabot.yml` for `github-actions` (plus the repo's package ecosystem if applicable).

## 3. Branch Ruleset (`Protect main`)

Create an active ruleset on `~DEFAULT_BRANCH` via `POST /repos/{owner}/{repo}/rulesets`:

- **Bypass:** Repository Admin (`actor_type: "RepositoryRole"`, `actor_id: 5`, `bypass_mode: "pull_request"`) so the owner can merge their own PRs while bot/write collaborators require owner approval.
- **Rules:**
  - `deletion`
  - `non_fast_forward`
  - `required_linear_history`
  - `pull_request`: `required_approving_review_count: 1`, `dismiss_stale_reviews_on_push: true`, `allowed_merge_methods: ["squash", "rebase"]`
  - `required_status_checks` (if `.github/workflows/` defines check job(s)): `strict_required_status_checks_policy: true` with the detected check context(s).

## 4. Verify

Inspect `GET /repos/{owner}/{repo}` and `GET /repos/{owner}/{repo}/rulesets` to confirm all settings are active.
