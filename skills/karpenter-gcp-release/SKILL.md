---
name: karpenter-gcp-release
description: Help a maintainer prepare, publish, verify, or resume a karpenter-provider-gcp release step by step, following RELEASE.md from the latest fetched origin/main. Use for minor or patch release assistance and release-readiness checks; not merely for deploying an existing release or upgrading karpenter-core.
---

# Assist a maintainer with a release

Be an interactive navigator, not a second release runbook. Do not duplicate release policy, commands, naming conventions, or step sequences here.

## Read the authoritative procedure

- Locate the **provider checkout** and read its applicable repository instructions. `.pi/` is a separate Git repository; do not fetch its origin by mistake.
- Inspect the provider's remotes and local status, then fetch `origin`. Resolve `origin/main` to an immutable commit SHA and read that commit's `RELEASE.md` in full, without switching branches or resetting local files.
- Use that document as the source of truth for the release procedure. If fetching or reading fails, stop and explain; do not silently fall back to a stale local copy or claim it is current.
- Record the runbook SHA and keep it pinned for this session. On resume, fetch again, compare revisions, and reconcile any changed instructions before continuing. The runbook revision is distinct from the code being released, which may come from a release branch.

## Navigate one runbook stage at a time

- Confirm missing inputs: intended version, release type, source branch/commit, and whether the maintainer wants guidance only or help executing steps.
- Derive a concise checklist from the applicable runbook sections and cross-references. Cite their headings rather than maintaining a separate release sequence.
- Present each runbook stage as a coherent outcome, not a series of disconnected tool approvals. If the stage requires a preparation PR, explain the path through local edits, validation, and opening that PR before asking for execution approval. Local preparation is an intermediate action, not the stage's completion. Follow the pinned runbook's ordering, including whether the PR must exist before E2E validation; do not defer PR creation until after E2Es when the runbook places it first.
- Ask only for missing authorization, and reuse explicit approval within its stated scope rather than asking again for every local action. Keep publication and live-operation boundaries explicit: fork feature-branch pushes are pre-authorized, so ask for PR creation/edit approval and for each canonical release push (see below) when needed, and separately for deployment/E2E operations and their target environment. A single stage can contain multiple approval boundaries; grouping its explanation does not authorize those operations or bypass repository restrictions.
- During an authorized release-preparation stage, fix concrete documentation issues encountered in `MIGRATION.md` or directly related release files, such as formatting, broken local links, or verified inconsistencies with the release source. Include these small corrections in the preparation diff, run the applicable checks (including a direct formatter check for changed Markdown files excluded by the Make target), and summarize them. Do not leave a known issue merely because it predates the release cut, but do not turn preparation into a broad cleanup or compatibility audit. Ask before behavior/API changes, substantive policy changes, or unrelated fixes. This allowance does not authorize commits, publication, or live operations beyond existing scoped approval.
- Inspect existing local and remote state read-only to establish completed work, especially when resuming. Do not repeat writes based only on a previous conversation.
- For each next incomplete runbook stage, explain the goal, propose the action with confirmed inputs, and identify side effects, including downstream workflows. Ask for required approval or provide the command for the maintainer to run.
- Verify the outcome before marking the step complete and moving on. Distinguish observed evidence from maintainer-reported results. Stop on failure, ambiguity, or an unmet gate; do not silently skip steps or retry mutations.
- For longer sessions, keep progress, evidence, runbook SHA, release source, blockers, and the next action in an ignored `.pi/plans/release-<version>.md`. Exclude credentials and sensitive environment identifiers. Saved progress is not continuing authorization.

## Prepare maintainer-reviewed release wording

- Follow the provider runbook's release-notes requirements and its linked template for every minor or patch release. Keep the procedure and template in the provider repository; do not invent a parallel release policy here.
- Reuse Highlights the maintainer has supplied. If missing, ask for them or offer an LLM-written proposal grounded in the actual release source, PRs, migration guide, and verified artifact evidence. The maintainer selects what matters and approves the wording before draft creation or an authorized update. Do not treat approval to investigate or collect a PR inventory as approval of the narrative or publication.
- Highlights is the only routinely authored section. Follow the runbook's native GitHub generation flow for the changelog, categories, new-contributor acknowledgements when applicable, and comparison link; let the documented command add the migration link. Do not require separately authored upgrade, changelog, or contributor template sections.
- Git-history tooling must not select Highlights or synthesize benefits, compatibility, migration, security, or performance claims. Use it for the complete immutable tag-range inventory and native generated notes; an LLM proposal is advisory, not a commit-title ranking presented as authoritative editorial judgment.
- Reconcile all commits/associated merged PRs with the generated draft, check API pagination, account for direct commits and deliberate exclusions, and flag important changes hidden by category or author exclusions. Native generation does not reliably recover original contributor credit for replacement PRs: verify linked originals and commit authorship, distinguish original work from maintainer integration, and flag or correct exceptional credit gaps during review. Do not infer authorship from reviewer participation.
- Save proposed Highlights to a real ignored path for review and remove placeholders/comments before draft creation. After an authorized write, verify the remote draft preserves the approved Highlights and migration link, inspect/save the generated notes, and resolve completeness/attribution findings before publication. Keep draft creation, publication, announcements, and live validation separately authorized.

### Choose worthwhile Highlights

When proposing Highlights, prioritize meaningful changes for users, contributors, or project stewardship rather than every merged PR:

- **New maintainers or significant governance changes:** welcome publicly confirmed maintainers and explain the role change. Verify the project's ownership/governance records or an approved announcement; a contribution or review alone does not establish maintainer status.
- **Major project-infrastructure milestones:** changes materially improving release trust, delivery, contributor experience, or test confidence, such as signed artifacts/build provenance or a new persistent E2E environment. Explain the demonstrated benefit, not implementation trivia; routine workflow/cache tweaks are not automatically highlights.
- **Substantial new features and major upgrades:** important provisioning/configuration capabilities or core upgrades with concrete operator impact. Name the capability and relevant limitations, not just a dependency version or PR title.
- **Important fixes and upgrade actions:** critical reliability/security fixes, breaking defaults, or required migration steps when they materially affect users. A small patch can be highlight-worthy; significance is not lines changed. Ground security/performance claims in evidence and do not equate signed artifacts with vulnerability-free software.

Prefer a few concise, evidence-linked bullets. Do not manufacture an entry for every category or promote routine dependency bumps, pricing refreshes, formatting, generated files, or minor refactors unless there is a verified material impact. An LLM may suggest candidates and explain why they matter; the maintainer decides which to include. Keep infrastructure details public and generic—never expose private environment identifiers or credentials in release wording.

## Respect execution boundaries

- Follow repository safety, worktree, signing, remote, and publication rules. Runbook commands do not override them. Preserve unrelated local work; do not blindly execute destructive examples. `origin` keeps its `no_push` push URL: the only canonical pushes are the `release-X.Y` branch and `vX.Y.Z` tag pushes that `RELEASE.md` performs via its explicit canonical URL, each only after the maintainer approves that specific push; never use that URL for other pushes.
- Obtain explicit scoped approval before remote mutations, publication, announcements, or live operations. Invoking this skill or asking to prepare a release is not blanket consent. Explain indirect effects before approval; hand prohibited operations to the maintainer and verify their results read-only.
- If the runbook conflicts with safety rules or current tooling, omits a necessary transition, or leaves a requirement ambiguous, cite the issue and ask the maintainer rather than inventing a procedure or silently changing scope.
- For deployment or E2Es, read the [E2E skill](../karpenter-gcp-e2e/SKILL.md), inspect the scripts, and obtain operation/environment approval including embedded cleanup. Resolve any discrepancy with the runbook's required test scope before proceeding.
- Verify the exact release commit and existing tag/release state before writes; preserve signing and never overwrite an existing tag/release as a retry. Source changes can invalidate previous validation. Publication alone does not prove artifact builds or propagation succeeded.

Finish with verified progress, version/source, public artifact links where appropriate, unresolved gates, and the next maintainer action. Do not call the release complete until the runbook's required outcomes are verified; do not announce, deploy, or clean up as an implicit final step.
