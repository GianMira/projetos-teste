# Repository Guidelines

## Project Structure & Module Organization
- Keep runtime code in `src/` and tests in `tests/`. Use feature-based folders (`src/auth/`, `src/payments/`) to keep related code close.
- Shared utilities belong in `src/lib/` with small, single-purpose modules. Avoid deep nesting unless a package boundary is clear.
- Configuration lives at the repo root (e.g., `.editorconfig`, lint configs). Place assets in `assets/` or `public/` depending on whether they are bundled or served static.

## Build, Test, and Development Commands
- `npm install` — install dependencies once package metadata exists.
- `npm run dev` — start a local dev server or watcher; keep hot-reload enabled where supported.
- `npm test` — run the test suite; use `npm test -- --watch` for rapid feedback.
- `npm run build` — produce a production bundle or compiled artifacts. Ensure builds are reproducible before pushing.

## Coding Style & Naming Conventions
- Use 2-space indentation and keep lines under 100 characters.
- Prefer modern ES modules and TypeScript when possible; suffix TypeScript files with `.ts` or `.tsx`.
- Name files by feature (`user-service.ts`, `invoice-router.ts`); tests mirror source names with `.test.ts`.
- Run formatters and linters (`npm run lint`, `npm run format`) before opening a PR; fix warnings rather than silencing them.

## Testing Guidelines
- Write fast, isolated tests; avoid network and time-based flakiness.
- Name tests with intent, mirroring the behavior under test (`handles missing token`, `rejects stale session`).
- Aim for meaningful coverage of critical paths (auth, payments, persistence). Add regression tests when fixing bugs.

## Commit & Pull Request Guidelines
- Use clear, present-tense commit messages (`Add token validation middleware`, `Fix pagination for invoices`); group related changes in a single commit.
- Keep PRs focused and under 300 lines when possible. Describe intent, key changes, and testing performed.
- Link issues or tickets in the PR description. Add screenshots or logs when UI or API responses change.
- Ensure the branch is rebased on `main` before requesting review and that CI (tests + lint + build) passes locally.

## Security & Configuration Tips
- Store secrets outside the repo; use environment variables and `.env.local` (gitignored) for local runs.
- Validate all inputs at boundaries (HTTP handlers, message consumers) and log authentication failures without leaking sensitive data.
