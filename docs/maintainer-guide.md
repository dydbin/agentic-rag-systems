# Maintainer Guide

This guide explains how to operate Agentic RAG Systems as an open-source project.

## Operating Model

This repository is the public implementation of a self-hostable MoE Agentic-RAG system.

Keep deployment-specific secrets and private runtime data outside this repository.

```text
public repository
  source code
  docs
  local examples
  tests
  safe configuration templates

private deployment environment
  secrets
  production domains
  real user documents
  database dumps
  vector snapshots
  operational logs
```

## Maintainer Rhythm

Use a small weekly loop:

1. Review new issues.
2. Link issues to `TASKS.md` task IDs.
3. Pick one small task.
4. Work in a feature branch.
5. Run tests.
6. Open a pull request.
7. Update docs and task status.
8. Merge into `main`.

## Branch Strategy

Use `main` as the stable branch.

Recommended flow:

```text
issue
  -> feature branch
  -> pull request
  -> review
  -> merge into main
```

Suggested branch names:

- `docs/quickstart-improvements`
- `backend/gradle-wrapper`
- `ai-layer/user-filter`
- `infra/qdrant-collection`
- `frontend/app-shell`

## Issue Labels

Start with GitHub default labels:

- `bug`
- `documentation`
- `enhancement`
- `good first issue`
- `help wanted`
- `question`

Optional project labels to add later:

- `backend`
- `ai-layer`
- `frontend`
- `infra`
- `security`
- `agentic-rag`
- `moe`
- `harness`

## Issue Template

Good issues include:

- task ID from `TASKS.md`
- goal
- files likely to change
- acceptance criteria
- verification command

Example:

```text
Task: T3-04
Goal: Add user_id to AI Layer ingest and query request models.
Acceptance criteria:
- request models include user_id
- tests cover user-scoped requests
- docs/api-contract.md is updated
Verification:
- python -m pytest
```

## Pull Request Rules

PRs should be small and reviewable.

Before merging:

- tests pass
- public docs are updated when behavior changes
- no private documents, secrets, local database files, vector snapshots, or model artifacts are included
- `TASKS.md` status is updated if the PR completes a task

## Release Strategy

Use lightweight semantic versions.

Suggested milestones:

- `v0.1.0`: open-source skeleton
- `v0.2.0`: document ingestion vertical slice
- `v0.3.0`: Agentic chat vertical slice
- `v0.4.0`: MoE expert routing MVP
- `v0.5.0`: Harness Engineering MVP

Release notes should include:

```text
Added
Changed
Fixed
Security
Known limitations
```

## Public Repo Checklist

Keep these files healthy:

- `README.md`
- `PROJECT.md`
- `TASKS.md`
- `CONTRIBUTING.md`
- `SECURITY.md`
- `LICENSE`
- `.env.example`
- `.gitignore`
- `.dockerignore`

## GitHub Settings Checklist

These are manual repository settings if automation is unavailable:

- Add description: `Open-source self-hostable MoE Agentic-RAG system for personal knowledge bases.`
- Add topics: `agentic-rag`, `rag`, `moe`, `fastapi`, `spring-boot`, `qdrant`, `mysql`, `llm`, `ai-agents`
- Enable Issues.
- Enable Dependabot alerts.
- Enable secret scanning if available.
- Add branch protection for `main` when collaboration starts.
- Require pull requests before merging once contributors join.

## First Maintainer Backlog

Create GitHub issues for:

- `T0-05`: Add Gradle wrapper.
- `T1-01`: Verify Docker Compose local infrastructure.
- `T1-02`: Validate MySQL schema.
- `T1-03`: Define Qdrant collection strategy.
- `T2-09`: Add Spring Boot AI Layer client skeleton.
- `T3-04`: Add user isolation fields to AI Layer request models.

This backlog creates the first open-source contribution surface without making the project too broad.
