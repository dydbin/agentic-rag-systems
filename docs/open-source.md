# Open Source Project Model

This repository is intended to be a public, self-hostable open-source project.

## What This Repo Should Contain

- product source code
- architecture documentation
- local development scripts
- Docker Compose for local infrastructure
- sample configuration through `.env.example`
- tests
- safe example data

## What This Repo Must Not Contain

- real user documents
- real chat logs
- database dumps
- vector database snapshots
- API keys
- JWT secrets
- production URLs
- private prompts
- paid model artifacts without redistribution rights

## Recommended Repo Mode

Use this repository as the public implementation.

For real hosted deployments, keep deployment-specific files elsewhere:

```text
public repo
  source code, docs, examples

private deployment config
  secrets, domains, cloud resources, production env files
```

## License

The project uses Apache-2.0.

This allows broad use, modification, and redistribution while keeping a clear patent grant and license terms.

## Contribution Model

Keep contributions task-driven:

- pick a task from `TASKS.md`
- keep changes small
- add tests or verification notes
- update docs when behavior changes
- never include private data
