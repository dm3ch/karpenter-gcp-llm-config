# Repository guidance

This is the GCP provider for Karpenter: a Go/Kubernetes controller with Helm charts, generated CRDs, and Ginkgo E2Es against real GKE infrastructure.

Root `AGENTS.md` symlinks here, in the separate `.pi/` Git repository. Commands and paths below are relative to the **provider root**, not `.pi/`. Check which repository a Git command will affect.

## Hard constraints

- Never push to canonical `origin`: its push URL stays `no_push` (check `git remote -v`; restore with `git remote set-url --push origin no_push`). Treat other non-fork remotes (e.g. `security-csr`) the same unless explicitly directed. The only exception is the maintainer-approved release process (`RELEASE.md`, `.pi/skills/karpenter-gcp-release/SKILL.md`): push only the `release-X.Y` branch or `vX.Y.Z` tag it names, using the explicit canonical URL from `RELEASE.md`, and never use that URL for anything else.
- Committing and pushing feature branches to the user's fork (`dm3ch`) is pre-authorized, including `--force-with-lease` after rebasing or amending your own branch; never plain `--force`, and never push the fork's `main` or release branches. Opening a PR, editing its title/body, marking it ready, or posting anything still needs approval. Open PRs as **draft**.
- Never post comments, issues, review requests, maintainer pings, or other human-directed messages without explicit approval. An E2E request alone is not permission to post its report.
- Exception: when the user approves opening a PR, that approval includes posting one new comment with the `/kind <kind>` Prow command on that PR (matching the PR body's kind) so the label is applied. It covers only that comment, on PRs you opened, and nothing else; do not add other commands (`/area`, `/label`, `/lgtm`, `/approve`, `/hold`) or text.
- Live GCP/Kubernetes/IAM/Terraform changes require explicit approval for the operation and target environment. Implementation/PR approval is not deployment, cleanup, reconciliation, or E2E approval. Deployment scripts can include cleanup: inspect their side effects before requesting consent.
- Never print, copy, summarize publicly, or commit credentials, service-account JSON, kubeconfigs, or sensitive environment identifiers/project IDs.
- Preserve GPG signing and hooks/checks. Stop for interactive signing help if needed; never bypass them without exact user authorization.
- Implement in an ignored `.worktree/` unless the user explicitly approves in-place edits. Preserve unrelated changes; no temporary sibling workspaces under `~/Workspace`.

## Greptile rules

Before planning, implementing, or reviewing changes, read `.greptile/rules.md`, `.greptile/config.json`, and `.greptile/files.json` from the provider root. Follow their applicable rules and instructions, and read the reference files listed in `.greptile/files.json` whose scopes match the changes. Treat these as shared implementation and review guidance, not just Greptile configuration; consult the current files rather than duplicating their rules here. Live operations still require the explicit approval described above.

## Research precedents

Prefer primary GCP/GKE documentation and established implementations when researching behavior or adapting an implementation:

- [kubernetes/cloud-provider-gcp](https://github.com/kubernetes/cloud-provider-gcp): GCE/GKE controller behavior, node identity, CSR approval and bootstrap sources.
- [Cluster Autoscaler GCE provider](https://github.com/kubernetes/autoscaler/tree/master/cluster-autoscaler/cloudprovider/gce): GCP/GKE instance, node-pool and capacity behavior.
- [kOps GCP sources](https://github.com/kubernetes/kops/tree/master/upup/pkg/fi/cloudup/gcetasks) and [GCP documentation](https://kops.sigs.k8s.io/getting_started/gce/): self-managed GCP infrastructure and bootstrap precedents; inspect related nodeup sources when relevant.
- [Official GKE documentation](https://docs.cloud.google.com/kubernetes-engine/docs), [GKE API reference](https://docs.cloud.google.com/kubernetes-engine/docs/reference/rest) and linked Google-maintained source: supported platform contracts, prerequisites and limitations.

Verify precedents against the applicable release and current provider source. Reuse relevant behavior where practical, cite pinned upstream source in adapted code, and document necessary differences. Managed GKE/MIG, standalone Karpenter VM and self-managed kOps trust/lifecycle models are not interchangeable; analogous code is design evidence, not proof of current GKE behavior. Use the configured web/source-fetch tools for external research, and keep live-operation consent boundaries unchanged.

## Code map and working style

- `cmd/controller/`: entrypoint; `pkg/cloudprovider/`: core integration.
- `pkg/apis/v1alpha1/`: provider APIs; `pkg/controllers/`: reconcilers.
- `pkg/providers/`: GCP/GKE adapters, instance types, pricing, images, disks, metadata, and node pool templates.
- `charts/`, `docs/`, `examples/`, `MIGRATION.md`: packaging and operator guidance.
- `test/suites/`, `test/pkg/`, `hack/`: E2Es, helpers, and generation/tooling.

Inspect nearby patterns first. Prefer small, idiomatic Go changes over new abstractions or broad refactors. Preserve controller-runtime/Karpenter conventions; consider nil/empty cloud responses, eventual consistency, typed errors, retries, and idempotency.

## Load the relevant skill

Paths are provider-root-relative:

| Task                                                | Skill                                                                 |
|-----------------------------------------------------|-----------------------------------------------------------------------|
| Unfamiliar architecture/subsystem context           | `.pi/skills/knowledge-base/SKILL.md`; verify synthesis against source |
| Go behavior changes or writing/reviewing unit tests | `.pi/skills/unit-testing/SKILL.md`                                    |
| Core upgrade/migration assessment                   | `.pi/skills/karpenter-core-upgrade/SKILL.md`                          |
| Recent GKE release notes → feature proposals        | `.pi/skills/gke-release-notes-review/SKILL.md`                        |
| Explicitly authorized live E2Es                     | `.pi/skills/karpenter-gcp-e2e/SKILL.md`                               |

## Validation

Inspect current `Makefile` and `.github/workflows/`; run the smallest applicable CI subset before claiming readiness or committing.

| Change                           | Checks                                                                                                         |
|----------------------------------|----------------------------------------------------------------------------------------------------------------|
| Go logic                         | Focused `go test` first; `make ut-test` for race-enabled `./pkg/...` tests; `make verify` for lint/format      |
| Generated APIs/CRDs/charts/data  | `make update`, inspect output, then `make verify-codegen`, `make verify-crds`, `make chart-lint` as applicable |
| Prose in `docs/` or `proposals/` | `make docs-lint` (`make docs-fix` rewrites); not a check for `.pi/` files                                      |
| Broad changes                    | `make presubmit`: toolchain, verify, and CI checks                                                             |

`make update` also tidies/downloads modules; do not run it for ordinary prose-only edits. `make verify` auto-fixes formatting; it and `verify-codegen` require the **entire tracked diff** clean, so distinguish expected edits from generated drift. Never bypass checks to publish. Go version lives in `go.mod`; `.golangci.yaml` defines import/format rules. `make toolchain` installs managed tools, not golangci-lint.

E2E infrastructure is persistent: `make e2e-setup` and `e2e-teardown` are retired. Maintenance/retirement procedures: `deploy/terraform-e2e/README.md`, with separate live consent. Make requires project/location; service-account keys are optional with appropriate gcloud/ADC authentication. `e2e-tests` defaults to `standard` (excludes GPU and extended local SSD), with Make concurrency 4; the agent E2E skill explicitly uses 20. Do not substitute unlocked `e2e-test` for that workflow.

## Design and publication

Significant architecture/API/operator-visible changes need a proposal using `proposals/0000-template.md` and `CONTRIBUTING.md`. Align docs, examples, charts, and `MIGRATION.md` with approved behavior.

Before pushing a branch or publishing a PR, rebase onto the latest target branch and rerun applicable checks. Follow `.github/PULL_REQUEST_TEMPLATE.md` and issue templates exactly: all required fields, appropriate `/kind`, honest docs/migration checklist, and `N/A` rather than a dangling `Fixes #`. No unsolicited comments or maintainer pings.

AI disclosure (CONTRIBUTING.md, "AI-assisted contributions"; follows Kubernetes AI guidance): every PR, issue or comment drafted with agent help must tick the AI box under "Special notes for your reviewer" truthfully (or state the use in the body when the template lacks it); never silently omit it. Do **not** add `Assisted-by`, `Co-authored-by`, `Co-developed-by` or other AI trailers to commits. Never post AI-written replies to reviewers as the user; draft them locally for the user to review and post.
