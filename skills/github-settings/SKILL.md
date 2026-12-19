---
name: github-settings
description: Configure GitHub repository settings, branch rulesets, security, and Dependabot. Use when setting up or hardening a GitHub repo.
---

# GitHub settings

Configure via `gh api` with an admin token; unset `GITHUB_TOKEN` if a codespace token lacks admin rights.

1. `PATCH /repos/{owner}/{repo}`: `allow_merge_commit: false`, `allow_squash_merge: true`, `allow_rebase_merge: true`, `delete_branch_on_merge: true`, `allow_auto_merge: true`, `allow_update_branch: true`, `has_wiki: false`, `has_projects: false`, `has_issues: true`.
2. `PUT /repos/{owner}/{repo}/actions/permissions/workflow`: `default_workflow_permissions: "read"`, `can_approve_pull_request_reviews: false`.
3. Enable `vulnerability-alerts` and `automated-security-fixes` via `PUT`, enable `secret_scanning` and `secret_scanning_push_protection` via `security_and_analysis` on public or Advanced Security repositories, and add `.github/dependabot.yml` for `github-actions` plus any repository package ecosystem.
4. Create an active `Protect main` ruleset on `~DEFAULT_BRANCH` via `POST /repos/{owner}/{repo}/rulesets`:
   - Set the bypass actor to Repository Admin (`actor_type: "RepositoryRole"`, `actor_id: 5`, `bypass_mode: "pull_request"`) so owners can merge their own pull requests while bots and write collaborators need owner approval.
   - Require `deletion`, `non_fast_forward`, `required_linear_history`, and `pull_request` (`required_approving_review_count: 1`, `dismiss_stale_reviews_on_push: true`, `allowed_merge_methods: ["squash", "rebase"]`).
   - If `.github/workflows/` defines check jobs, add `required_status_checks` with `strict_required_status_checks_policy: true` and the detected check contexts.
5. Verify settings are active via `GET /repos/{owner}/{repo}` and `GET /repos/{owner}/{repo}/rulesets`.
